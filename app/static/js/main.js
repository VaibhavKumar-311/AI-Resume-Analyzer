/**
 * AI Resume Analyzer Pro - Main Dashboard Script
 */

document.addEventListener("DOMContentLoaded", function () {
    const uploadForm = document.querySelector("form[enctype='multipart/form-data']");
    
    if (uploadForm) {
        uploadForm.addEventListener("submit", function (e) {
            const submitBtn = uploadForm.querySelector("button");
            if (submitBtn) {
                submitBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin me-2"></i> Analyzing Resume...';
                submitBtn.disabled = true;
            }
        });
    }
});
