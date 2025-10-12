const askBtn = document.getElementById('askBtn');
const questionInput = document.getElementById('question');
const resultDiv = document.getElementById('result');
const studentIdInput = document.getElementById('student_id');
const progressDiv = document.getElementById('progress');
const buttonText = document.getElementById('buttonText');
const loadingSpinner = document.getElementById('loadingSpinner');

// Set default student ID if empty
if (!studentIdInput.value) {
  studentIdInput.value = 'student001';
}

// Handle Enter key in textarea
questionInput.addEventListener('keydown', (e) => {
  if (e.key === 'Enter' && !e.shiftKey) {
    e.preventDefault();
    askBtn.click();
  }
});

askBtn.addEventListener('click', async () => {
  const question = questionInput.value.trim();
  const student_id = studentIdInput.value.trim() || 'student001';

  if (!question) {
    showError('Please enter a question!');
    return;
  }

  // Show loading state
  setLoading(true);
  resultDiv.innerHTML = '';

  try {
    const response = await fetch('https://edumcp-backend.onrender.com/api/ask', {
      method: 'POST',
      headers: { 
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify({ question, student_id }),
    });

    if (!response.ok) {
      throw new Error(`HTTP ${response.status}: ${response.statusText}`);
    }

    const data = await response.json();

    // Display results
    resultDiv.innerHTML = `
      <div class="space-y-4">
        <!-- AI Answer Section -->
        <div class="bg-gradient-to-r from-green-50 to-emerald-50 border border-green-200 rounded-lg p-4">
          <div class="flex items-center mb-2">
            <svg class="w-5 h-5 text-green-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"></path>
            </svg>
            <h3 class="font-semibold text-green-800">Tutor's Explanation</h3>
          </div>
          <div class="text-gray-700 leading-relaxed">${formatAnswer(data.answer)}</div>
        </div>

        <!-- Quiz Section -->
        <div class="bg-gradient-to-r from-yellow-50 to-amber-50 border border-yellow-200 rounded-lg p-4">
          <div class="flex items-center mb-2">
            <svg class="w-5 h-5 text-yellow-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8.228 9c.549-1.165 2.03-2 3.772-2 2.21 0 4 1.343 4 3 0 1.4-1.278 2.575-3.006 2.907-.542.104-.994.54-.994 1.093m0 3h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
            <h3 class="font-semibold text-yellow-800">Quiz Yourself</h3>
          </div>
          <div class="text-gray-700 italic">${data.quiz_question}</div>
        </div>
      </div>
    `;

    // Clear the question input
    questionInput.value = '';

  } catch (err) {
    console.error('Error:', err);
    showError(`Failed to get answer. ${err.message}. Make sure the backend is running on http://localhost:5000`);
  } finally {
    setLoading(false);
  }
});

function formatAnswer(answer) {
  // Simple formatting: preserve line breaks and add basic styling
  return answer
    .replace(/\n/g, '<br>')
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>');
}

function showError(message) {
  resultDiv.innerHTML = `
    <div class="bg-red-50 border border-red-200 rounded-lg p-4">
      <div class="flex items-center">
        <svg class="w-5 h-5 text-red-600 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
        </svg>
        <span class="text-red-800 font-medium">Error</span>
      </div>
      <p class="text-red-700 mt-1">${message}</p>
    </div>
  `;
}

function setLoading(loading) {
  if (loading) {
    buttonText.textContent = 'Thinking...';
    loadingSpinner.classList.remove('hidden');
    askBtn.disabled = true;
    askBtn.classList.add('opacity-75', 'cursor-not-allowed');
  } else {
    buttonText.textContent = 'Ask Tutor';
    loadingSpinner.classList.add('hidden');
    askBtn.disabled = false;
    askBtn.classList.remove('opacity-75', 'cursor-not-allowed');
  }
}

// Welcome message
window.addEventListener('load', () => {
  resultDiv.innerHTML = `
    <div class="bg-blue-50 border border-blue-200 rounded-lg p-4 text-center">
      <div class="text-blue-600 mb-2">
        <svg class="w-8 h-8 mx-auto" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.746 0 3.332.477 4.5 1.253v13C19.832 18.477 18.246 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"></path>
        </svg>
      </div>
      <p class="text-blue-800 font-medium">Welcome to EduMCP!</p>
      <p class="text-blue-600 text-sm mt-1">Ask me anything you'd like to learn about. I'll provide explanations using the latest information and help you test your knowledge.</p>
    </div>
  `;
});
