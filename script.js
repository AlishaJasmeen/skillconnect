document.addEventListener('DOMContentLoaded', function() {
    // Contact form submission (used in index.html)
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
      const responseMessage = document.getElementById('response-message');
      contactForm.addEventListener('submit', function(event) {
        event.preventDefault(); // Prevent default submission
        // Simulate a delay for form submission
        setTimeout(function() {
          responseMessage.textContent = 'Thank you for your message!';
          contactForm.reset();
        }, 1000);
      });
    }
  
    // Sidebar toggle (used in portal.html and userprofile.html)
    const sidebar = document.querySelector('.sidebar');
    const toggleSidebar = document.querySelector('.toggle-sidebar');
    if (toggleSidebar && sidebar) {
      toggleSidebar.addEventListener('click', () => {
        sidebar.classList.toggle('active');
      });
    }
  
    // Assignment form submission (used in userprofile.html)
    const assignmentForm = document.getElementById('assignmentForm');
    if (assignmentForm) {
      const submittedFiles = document.getElementById('submittedFiles');
      assignmentForm.addEventListener('submit', (event) => {
        event.preventDefault();
        const assignmentTitle = document.getElementById('assignmentTitle').value;
        const submittedFile = document.getElementById('assignmentFile').value;
        if (assignmentTitle && submittedFile) {
          const submissionItem = document.createElement('div');
          submissionItem.className = 'submission-item';
          submissionItem.innerHTML = `<h3>${assignmentTitle}</h3><p>${submittedFile}</p>`;
          submittedFiles.appendChild(submissionItem);
          assignmentForm.reset();
          alert('Assignment submitted successfully!');
        } else {
          alert('Please fill out all fields before submitting.');
        }
      });
    }
  });
  