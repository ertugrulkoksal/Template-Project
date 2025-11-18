
document.addEventListener('DOMContentLoaded', function() {
    const quizForm = document.getElementById('quiz-form');
    if (!quizForm) {
        return; // Quiz formu bu sayfada yoksa devam etme
    }

    const questionsContainer = document.getElementById('quiz-questions-container');
    const questions = Array.from(questionsContainer.getElementsByClassName('soru'));
    const nextBtn = document.getElementById('next-btn');
    const prevBtn = document.getElementById('prev-btn');
    const submitBtn = document.getElementById('submit-btn');
    const progressText = document.getElementById('quiz-progress');

    let currentQuestionIndex = 0;
    const totalQuestions = questions.length;

    function showQuestion(index) {
        // Tüm soruları gizle
        questions.forEach(q => q.style.display = 'none');
        
        // Sadece mevcut soruyu göster
        if (questions[index]) {
            questions[index].style.display = 'block';
        }

        // İlerleme metnini güncelle
        progressText.textContent = `Soru ${index + 1} / ${totalQuestions}`;

        // Butonların görünürlüğünü ayarla
        prevBtn.style.display = index === 0 ? 'none' : 'inline-block';
        nextBtn.style.display = index === totalQuestions - 1 ? 'none' : 'inline-block';
        submitBtn.style.display = index === totalQuestions - 1 ? 'inline-block' : 'none';
    }

    nextBtn.addEventListener('click', () => {
        // Bir sonraki soruya geçmeden önce mevcut sorunun cevaplandığından emin ol
        const currentQuestionInputs = questions[currentQuestionIndex].querySelectorAll('input[type="radio"]');
        const isAnswered = Array.from(currentQuestionInputs).some(input => input.checked);

        if (!isAnswered) {
            alert('Lütfen devam etmeden önce bir şık seçin.');
            return;
        }

        if (currentQuestionIndex < totalQuestions - 1) {
            currentQuestionIndex++;
            showQuestion(currentQuestionIndex);
        }
    });

    prevBtn.addEventListener('click', () => {
        if (currentQuestionIndex > 0) {
            currentQuestionIndex--;
            showQuestion(currentQuestionIndex);
        }
    });

    // Form gönderilmeden önce tüm soruların cevaplandığından emin ol (opsiyonel ama iyi bir pratik)
    quizForm.addEventListener('submit', (event) => {
        const allAnswered = questions.every((q, index) => {
            const inputs = q.querySelectorAll(`input[name="soru${index + 1}"]`);
            return Array.from(inputs).some(input => input.checked);
        });

        if (!allAnswered) {
            event.preventDefault(); // Formu göndermeyi engelle
            alert('Lütfen testi bitirmeden önce tüm soruları cevaplayın.');
        }
    });

    // Başlangıçta ilk soruyu göster
    showQuestion(currentQuestionIndex);
});
