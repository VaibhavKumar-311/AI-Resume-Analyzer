/**
 * AI Resume Analyzer Pro - Auth JavaScript (Interactive Features)
 */

document.addEventListener("DOMContentLoaded", function () {
    // 1. Sliding & Switching Tabs Functionality
    const tabSlider = document.getElementById("tabSlider");
    const tabLogin = document.getElementById("tab-login");
    const tabRegister = document.getElementById("tab-register");
    const panelLogin = document.getElementById("panel-login");
    const panelRegister = document.getElementById("panel-register");

    window.switchTab = function (mode) {
        if (mode === "login") {
            // Update active buttons
            tabLogin.classList.add("active");
            tabLogin.setAttribute("aria-selected", "true");
            tabRegister.classList.remove("active");
            tabRegister.setAttribute("aria-selected", "false");
            
            // Slide the slider
            tabSlider.style.transform = "translateX(0%)";
            
            // Switch panels
            panelRegister.classList.remove("active");
            setTimeout(() => {
                panelRegister.style.display = "none";
                panelLogin.style.display = "block";
                setTimeout(() => panelLogin.classList.add("active"), 50);
            }, 300);
            
            // Update URL query / state subtly if needed, but not required
            document.title = "AI Resume Analyzer Pro – Login";
        } else {
            // Update active buttons
            tabRegister.classList.add("active");
            tabRegister.setAttribute("aria-selected", "true");
            tabLogin.classList.remove("active");
            tabLogin.setAttribute("aria-selected", "false");
            
            // Slide the slider
            tabSlider.style.transform = "translateX(100%)";
            
            // Switch panels
            panelLogin.classList.remove("active");
            setTimeout(() => {
                panelLogin.style.display = "none";
                panelRegister.style.display = "block";
                setTimeout(() => panelRegister.classList.add("active"), 50);
            }, 300);
            
            document.title = "AI Resume Analyzer Pro – Register";
        }
    };

    // Ensure the default mode is set correctly with animations
    const currentMode = panelLogin.classList.contains("active") ? "login" : "register";
    if (currentMode === "register") {
        // Instant set to register to avoid weird animation on load
        tabSlider.style.transition = "none";
        tabSlider.style.transform = "translateX(100%)";
        panelLogin.style.display = "none";
        panelRegister.style.display = "block";
        panelRegister.classList.add("active");
        // Re-enable transition
        setTimeout(() => {
            tabSlider.style.transition = "";
        }, 100);
    } else {
        panelRegister.style.display = "none";
        panelLogin.style.display = "block";
        panelLogin.classList.add("active");
    }

    // 2. Typing Animation Text
    const words = ["Analyze Resume", "Boost ATS Score", "Get Hired Faster"];
    let wordIndex = 0;
    let charIndex = 0;
    let isDeleting = false;
    const typingTextEl = document.getElementById("typingText");

    function type() {
        if (!typingTextEl) return;
        
        const currentWord = words[wordIndex];
        if (isDeleting) {
            typingTextEl.textContent = currentWord.substring(0, charIndex - 1);
            charIndex--;
        } else {
            typingTextEl.textContent = currentWord.substring(0, charIndex + 1);
            charIndex++;
        }

        let typeSpeed = isDeleting ? 40 : 80;

        if (!isDeleting && charIndex === currentWord.length) {
            // Pause at complete word
            typeSpeed = 2200;
            isDeleting = true;
        } else if (isDeleting && charIndex === 0) {
            isDeleting = false;
            wordIndex = (wordIndex + 1) % words.length;
            // Pause before starting next word
            typeSpeed = 400;
        }

        setTimeout(type, typeSpeed);
    }
    
    // Start typing if left branding panel exists
    if (typingTextEl) {
        setTimeout(type, 800);
    }

    // 3. Show / Hide Password
    window.togglePassword = function (inputId, btnEl) {
        const input = document.getElementById(inputId);
        const icon = btnEl.querySelector("i");
        if (input.type === "password") {
            input.type = "text";
            icon.classList.remove("fa-eye");
            icon.classList.add("fa-eye-slash");
        } else {
            input.type = "password";
            icon.classList.remove("fa-eye-slash");
            icon.classList.add("fa-eye");
        }
    };

    // 4. Password Strength Meter
    const strengthMeter = document.getElementById("strengthMeter");
    const strengthBar = document.getElementById("strengthBar");
    const strengthLabel = document.getElementById("strengthLabel");

    window.updateStrength = function (password) {
        if (!password) {
            strengthMeter.style.display = "none";
            strengthLabel.style.display = "none";
            return;
        }

        strengthMeter.style.display = "block";
        strengthLabel.style.display = "block";

        let score = 0;
        if (password.length >= 6) score++;
        if (password.length >= 10) score++;
        if (/[A-Z]/.test(password)) score++;
        if (/[0-9]/.test(password)) score++;
        if (/[^A-Za-z0-9]/.test(password)) score++;

        let percentage = (score / 5) * 100;
        strengthBar.style.width = percentage + "%";

        if (score <= 2) {
            strengthBar.style.backgroundColor = "#ef4444"; // Weak red
            strengthLabel.textContent = "Weak password (add uppercase, numbers, or symbols)";
            strengthLabel.style.color = "#fca5a5";
        } else if (score <= 4) {
            strengthBar.style.backgroundColor = "#eab308"; // Medium yellow
            strengthLabel.textContent = "Medium strength (good choice)";
            strengthLabel.style.color = "#fef08a";
        } else {
            strengthBar.style.backgroundColor = "#22c55e"; // Strong green
            strengthLabel.textContent = "Strong password (secure)";
            strengthLabel.style.color = "#bbf7d0";
        }
    };

    // 5. Submit Button Loaders
    const loginForm = document.getElementById("loginForm");
    const registerForm = document.getElementById("registerForm");

    if (loginForm) {
        loginForm.addEventListener("submit", function () {
            const btn = document.getElementById("loginBtn");
            const text = btn.querySelector(".btn-text");
            const loader = btn.querySelector(".btn-loader");
            text.classList.add("d-none");
            loader.classList.remove("d-none");
            btn.disabled = true;
        });
    }

    if (registerForm) {
        registerForm.addEventListener("submit", function () {
            const btn = document.getElementById("registerBtn");
            const text = btn.querySelector(".btn-text");
            const loader = btn.querySelector(".btn-loader");
            text.classList.add("d-none");
            loader.classList.remove("d-none");
            btn.disabled = true;
        });
    }

    // 6. Floating AI Particles Animation
    const canvas = document.getElementById("particleCanvas");
    if (canvas) {
        const ctx = canvas.getContext("2d");
        let particles = [];
        
        function resizeCanvas() {
            canvas.width = window.innerWidth;
            canvas.height = window.innerHeight;
        }
        
        window.addEventListener("resize", resizeCanvas);
        resizeCanvas();

        class Particle {
            constructor() {
                this.x = Math.random() * canvas.width;
                this.y = Math.random() * canvas.height;
                this.radius = Math.random() * 2 + 0.5;
                this.speedX = Math.random() * 0.4 - 0.2;
                this.speedY = Math.random() * 0.4 - 0.2;
                this.color = Math.random() > 0.5 ? "rgba(99, 102, 241, " : "rgba(6, 182, 212, ";
                this.alpha = Math.random() * 0.5 + 0.1;
                this.alphaDirection = Math.random() > 0.5 ? 0.005 : -0.005;
            }

            update() {
                this.x += this.speedX;
                this.y += this.speedY;

                // Wrap around edges
                if (this.x < 0) this.x = canvas.width;
                if (this.x > canvas.width) this.x = 0;
                if (this.y < 0) this.y = canvas.height;
                if (this.y > canvas.height) this.y = 0;

                // Pulsate opacity
                this.alpha += this.alphaDirection;
                if (this.alpha > 0.7 || this.alpha < 0.1) {
                    this.alphaDirection = -this.alphaDirection;
                }
            }

            draw() {
                ctx.beginPath();
                ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);
                ctx.fillStyle = this.color + this.alpha + ")";
                ctx.fill();
            }
        }

        // Initialize particles
        const particleCount = Math.min(60, Math.floor((canvas.width * canvas.height) / 25000));
        for (let i = 0; i < particleCount; i++) {
            particles.push(new Particle());
        }

        function animate() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            
            // Draw connections for nearby particles
            ctx.strokeStyle = "rgba(99, 102, 241, 0.05)";
            ctx.lineWidth = 0.5;
            for (let i = 0; i < particles.length; i++) {
                for (let j = i + 1; j < particles.length; j++) {
                    const dx = particles[i].x - particles[j].x;
                    const dy = particles[i].y - particles[j].y;
                    const dist = Math.sqrt(dx * dx + dy * dy);
                    if (dist < 100) {
                        ctx.beginPath();
                        ctx.moveTo(particles[i].x, particles[i].y);
                        ctx.lineTo(particles[j].x, particles[j].y);
                        ctx.stroke();
                    }
                }
            }

            particles.forEach((p) => {
                p.update();
                p.draw();
            });
            
            requestAnimationFrame(animate);
        }
        
        animate();
    }
});
