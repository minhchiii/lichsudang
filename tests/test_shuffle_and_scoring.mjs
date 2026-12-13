import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { fisherYatesShuffle } from '../src/utils/shuffle.ts';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const ROOT_DIR = path.resolve(__dirname, '..');
const QUESTIONS_PATH = path.join(ROOT_DIR, 'public', 'data', 'questions.json');

const OPTION_LABELS = ['A', 'B', 'C', 'D'];
const ITERATIONS = 200;

/**
 * Tái hiện chính xác logic 2 tầng Fisher-Yates của QuizEngine.tsx
 * (Tầng 1: thứ tự câu hỏi; Tầng 2: thứ tự 4 phương án A/B/C/D).
 */
function prepareQuizItems(questions) {
  const orderedQuestions = fisherYatesShuffle(questions);
  return orderedQuestions.map((q) => ({
    question: q,
    shuffledOptions: fisherYatesShuffle(q.options),
  }));
}

/**
 * Tái hiện chính xác logic chấm điểm theo correctOptionId của QuizEngine.tsx.
 */
function gradeQuizSession(items, answers) {
  let correctCount = 0;
  for (const item of items) {
    const chosenId = answers[item.question.id];
    if (chosenId === item.question.correctOptionId) {
      correctCount += 1;
    }
  }
  const total = items.length;
  const scoreScale10 = total > 0 ? Math.round((correctCount / total) * 1000) / 100 : 0;
  return { total, correctCount, scoreScale10 };
}

function main() {
  const questions = JSON.parse(fs.readFileSync(QUESTIONS_PATH, 'utf-8'));
  assert.equal(questions.length, 335, `Kỳ vọng 335 câu, nhận ${questions.length}`);

  // 1. Thống kê độ lệch gốc trước khi xáo trộn
  const rawIndexCounts = [0, 0, 0, 0];
  for (const q of questions) {
    const idx = q.options.findIndex((o) => o.id === q.correctOptionId);
    assert.ok(idx >= 0 && idx < 4, `Câu ${q.id} có correctOptionId không hợp lệ`);
    rawIndexCounts[idx] += 1;
  }

  // 2. Kiểm tra tính bất biến (immutability) và bảo toàn phần tử của fisherYatesShuffle
  const sampleQ = questions[0];
  const originalOptionsSnapshot = JSON.stringify(sampleQ.options);
  const shuffledSample = fisherYatesShuffle(sampleQ.options);
  assert.equal(JSON.stringify(sampleQ.options), originalOptionsSnapshot, 'fisherYatesShuffle không được làm đột biến mảng gốc');
  assert.deepEqual(
    shuffledSample.map((o) => o.id).sort(),
    sampleQ.options.map((o) => o.id).sort(),
    'fisherYatesShuffle phải bảo toàn đủ tập phần tử'
  );

  // 3. Chạy 200 lượt xáo trộn 2 tầng trên toàn bộ 335 câu thật
  const shuffledSlotCounts = [0, 0, 0, 0];
  const firstQuestionIds = new Set();
  const q001SlotCounts = [0, 0, 0, 0];

  for (let run = 0; run < ITERATIONS; run += 1) {
    const items = prepareQuizItems(questions);
    assert.equal(items.length, questions.length);
    firstQuestionIds.add(items[0].question.id);

    // Kiểm bảo toàn tập câu hỏi không trùng/không thiếu
    const seenQids = new Set(items.map((it) => it.question.id));
    assert.equal(seenQids.size, questions.length, `Lượt ${run}: danh sách câu bị trùng hoặc thiếu`);

    for (const item of items) {
      const correctIdx = item.shuffledOptions.findIndex(
        (opt) => opt.id === item.question.correctOptionId
      );
      assert.ok(correctIdx >= 0 && correctIdx < 4, `Lượt ${run}: mất đáp án đúng ở ${item.question.id}`);
      shuffledSlotCounts[correctIdx] += 1;

      if (item.question.id === 'Q001') {
        q001SlotCounts[correctIdx] += 1;
      }

      // Đảm bảo đáp án đúng tìm được theo text vẫn khớp tuyệt đối với bản gốc
      const origCorrect = item.question.options.find((o) => o.id === item.question.correctOptionId);
      assert.equal(item.shuffledOptions[correctIdx].text, origCorrect.text);
    }

    // 4. Kiểm thử chấm điểm trên mỗi lượt đã xáo trộn
    // 4a. Chọn đúng tất cả theo correctOptionId (dù đáp án nằm ở bất kỳ vị trí A/B/C/D nào)
    const allCorrectAnswers = {};
    const allWrongAnswers = {};
    const halfCorrectAnswers = {};
    items.forEach((item, idx) => {
      allCorrectAnswers[item.question.id] = item.question.correctOptionId;
      const wrongOpt = item.shuffledOptions.find((o) => o.id !== item.question.correctOptionId);
      allWrongAnswers[item.question.id] = wrongOpt.id;
      halfCorrectAnswers[item.question.id] = idx % 2 === 0 ? item.question.correctOptionId : wrongOpt.id;
    });

    const resPerfect = gradeQuizSession(items, allCorrectAnswers);
    assert.equal(resPerfect.correctCount, questions.length);
    assert.equal(resPerfect.scoreScale10, 10);

    const resZero = gradeQuizSession(items, allWrongAnswers);
    assert.equal(resZero.correctCount, 0);
    assert.equal(resZero.scoreScale10, 0);

    const expectedHalf = Math.ceil(questions.length / 2);
    const resHalf = gradeQuizSession(items, halfCorrectAnswers);
    assert.equal(resHalf.correctCount, expectedHalf);
    assert.equal(resHalf.scoreScale10, Math.round((expectedHalf / questions.length) * 1000) / 100);
  }

  const totalSamples = ITERATIONS * questions.length;
  const percentages = shuffledSlotCounts.map((c) => (c / totalSamples) * 100);

  console.log('=== KẾT QUẢ KIỂM THỬ XÁO TRỘN & CHẤM ĐIỂM (200 lượt x 335 câu = 67.000 mẫu) ===');
  console.log(
    'Phân bố GỐC trước shuffle:',
    rawIndexCounts.map((c, i) => `${OPTION_LABELS[i]}=${c} (${((c / questions.length) * 100).toFixed(2)}%)`).join(' | ')
  );
  console.log(
    'Phân bố SAU Fisher-Yates:',
    shuffledSlotCounts.map((c, i) => `${OPTION_LABELS[i]}=${c} (${percentages[i].toFixed(2)}%)`).join(' | ')
  );
  console.log(`Số câu khác nhau xuất hiện ở vị trí #1 qua 200 lượt: ${firstQuestionIds.size}/200`);
  console.log(
    'Phân bố riêng câu Q001 qua 200 lượt:',
    q001SlotCounts.map((c, i) => `${OPTION_LABELS[i]}=${c}`).join(' | ')
  );

  // Ràng buộc kiểm chứng thống kê
  assert.ok(firstQuestionIds.size >= 120, `Thứ tự câu hỏi xáo trộn chưa đủ đa dạng (${firstQuestionIds.size})`);
  for (let i = 0; i < 4; i += 1) {
    assert.ok(
      percentages[i] >= 24.0 && percentages[i] <= 26.0,
      `Vị trí ${OPTION_LABELS[i]} lệch khỏi ~25%: ${percentages[i].toFixed(2)}%`
    );
    assert.ok(q001SlotCounts[i] >= 25, `Q001 ở vị trí ${OPTION_LABELS[i]} quá thấp: ${q001SlotCounts[i]}`);
  }

  console.log('[PASS] Thuật toán Fisher-Yates triệt tiêu lệch đáp án gốc & chấm điểm chính xác 100% theo correctOptionId.');
}

main();
