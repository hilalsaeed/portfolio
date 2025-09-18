// Portfolio Website - Professional Design with Network Animation

document.addEventListener('DOMContentLoaded', function() {
    initLoadingScreen();
    initNetworkBackground();
    initNavigation();
    initAnimations();
    initThemeToggle();
});

// Smooth scroll function for the down arrow
function scrollToSection(selector) {
    const section = document.querySelector(selector);
    if (section) {
        section.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
}

// Loading Screen - Show on home page direct visits
function initLoadingScreen() {
    const loadingScreen = document.getElementById('loading-screen');
    const mainContent = document.getElementById('main-content');
    const currentPath = window.location.pathname;
    
    // Check if this is a direct visit to home page (URL entry, refresh, or first visit)
    const isDirectHomeVisit = (currentPath === '/' || currentPath === '') && 
                             (performance.navigation.type === 0 || 
                              performance.navigation.type === 1 || 
                              performance.navigation.type === undefined ||
                              !sessionStorage.getItem('navigationActive'));
    
    if (isDirectHomeVisit) {
        // Mark that we're in navigation mode for this session
        sessionStorage.setItem('navigationActive', 'true');
        
        // Start typewriter effect, then loading sequence
        startTypewriterEffect(() => {
            // After typewriter is complete, start loading progress
            startLoadingSequence();
            
            // Fade out after total sequence is complete
            setTimeout(() => {
                loadingScreen.classList.add('fade-out');
                mainContent.classList.add('show');
                
                setTimeout(() => {
                    loadingScreen.style.display = 'none';
                }, 800);
            }, 3000); // 3 seconds for loading progress
        });
    } else {
        // Skip main loading screen for internal navigation
        loadingScreen.style.display = 'none';
        mainContent.classList.add('show');
        
        // Show page-specific loading if needed
        if (currentPath === '/blog') {
            showBlogLoadingAnimation();
        }
    }
}

// Start the loading progress sequence
function startLoadingSequence() {
    const loadingProgress = document.getElementById('loading-progress');
    const progressBar = document.querySelector('.progress-bar');
    
    if (loadingProgress && progressBar) {
        // Show the loading progress section
        loadingProgress.classList.add('show');
        
        // Start the progress bar animation
        setTimeout(() => {
            progressBar.classList.add('start-loading');
        }, 200);
    }
}

// Typewriter effect for loading screen
function startTypewriterEffect(callback) {
    const firstText = "hi :)";
    const secondText = "Welcome to Hilal's portfolio and blogs";
    const typewriterElement = document.getElementById('typewriter-text');
    const cursorElement = document.getElementById('typewriter-cursor');
    
    if (!typewriterElement) {
        if (callback) callback();
        return;
    }
    
    let index = 0;
    const typingSpeed = 80; // milliseconds per character
    let currentPhase = 'first'; // 'first', 'clear', or 'second'
    let currentText = firstText;
    
    function typeNextCharacter() {
        if (index < currentText.length) {
            typewriterElement.textContent = currentText.slice(0, index + 1);
            index++;
            setTimeout(typeNextCharacter, typingSpeed);
        } else {
            // First phase complete
            if (currentPhase === 'first') {
                // Pause, then clear and start second phase
                setTimeout(() => {
                    // Clear the text
                    typewriterElement.textContent = '';
                    // Set up for second phase
                    currentPhase = 'second';
                    currentText = secondText;
                    index = 0;
                    setTimeout(typeNextCharacter, 200); // Brief pause after clearing
                }, 1000); // Pause before clearing
            } else {
                // Second phase complete - hide cursor after typing is complete
                setTimeout(() => {
                    if (cursorElement) {
                        cursorElement.style.display = 'none';
                    }
                    // Call the callback to start next sequence
                    if (callback) {
                        setTimeout(callback, 300); // Small pause before starting loading
                    }
                }, 500);
            }
        }
    }
    
    // Start typing after a brief delay
    setTimeout(typeNextCharacter, 500);
}

// Blog page loading animation
function showBlogLoadingAnimation() {
    // Create blog loading overlay
    const blogLoader = document.createElement('div');
    blogLoader.className = 'blog-loading-overlay';
    blogLoader.innerHTML = `
        <div class="blog-loading-content">
            <div class="blog-loading-spinner"></div>
            <div class="blog-loading-text">Loading blogs</div>
            <div class="blog-loading-dots"><span>.</span><span>.</span><span>.</span></div>
        </div>
    `;
    
    document.body.appendChild(blogLoader);
    
    // Remove after animation completes
    setTimeout(() => {
        blogLoader.classList.add('fade-out');
        setTimeout(() => {
            if (blogLoader.parentNode) {
                blogLoader.parentNode.removeChild(blogLoader);
            }
        }, 500);
    }, 1500);
}

// Network Background Animation (Reduced Intensity)
function initNetworkBackground() {
    const canvas = document.getElementById('network-canvas');
    if (!canvas) return;
    
    const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    
    const nodes = [];
    const connections = [];
    
    // Create more network nodes for better visibility
    for (let i = 0; i < 60; i++) {
        nodes.push({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height,
            vx: (Math.random() - 0.5) * 0.3,
            vy: (Math.random() - 0.5) * 0.3,
            size: 1 + Math.random() * 2,
            pulse: Math.random() * Math.PI * 2,
            connected: []
        });
    }
    
    // Create connections
    nodes.forEach((node, i) => {
        nodes.forEach((otherNode, j) => {
            if (i !== j) {
                const dx = node.x - otherNode.x;
                const dy = node.y - otherNode.y;
                const distance = Math.sqrt(dx * dx + dy * dy);
                
                if (distance < 150 && node.connected.length < 3) {
                    connections.push({
                        from: i,
                        to: j,
                        opacity: 0,
                        pulse: Math.random() * Math.PI * 2,
                        signals: [] // Array to store traveling signals
                    });
                    node.connected.push(j);
                }
            }
        });
    });
    
    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        const time = Date.now() * 0.001;
        
        // Get theme-aware colors once per frame
        const rootStyles = getComputedStyle(document.documentElement);
        const nodeColorRGB = rootStyles.getPropertyValue('--network-node-color').trim();
        const lineColorRGB = rootStyles.getPropertyValue('--network-line-color').trim();
        const signalColorRGB = rootStyles.getPropertyValue('--network-signal-color').trim();
        
        // Update and draw connections with traveling signals
        connections.forEach(conn => {
            const fromNode = nodes[conn.from];
            const toNode = nodes[conn.to];
            
            conn.pulse += 0.01;
            const pulseOpacity = (Math.sin(conn.pulse) + 1) * 0.2;
            
            // Draw connection line
            ctx.beginPath();
            ctx.moveTo(fromNode.x, fromNode.y);
            ctx.lineTo(toNode.x, toNode.y);
            ctx.strokeStyle = `rgba(${lineColorRGB}, ${pulseOpacity})`;
            ctx.lineWidth = 1.5;
            ctx.shadowColor = `rgba(${lineColorRGB}, 0.5)`;
            ctx.shadowBlur = 3;
            ctx.stroke();
            
            // Add new signals randomly
            if (Math.random() < 0.008) { // ~0.8% chance per frame
                conn.signals.push({
                    progress: 0,
                    direction: Math.random() > 0.5 ? 1 : -1, // Random direction
                    intensity: 0.3 + Math.random() * 0.7,
                    speed: 0.012 + Math.random() * 0.008
                });
            }
            
            // Update and draw signals
            conn.signals = conn.signals.filter(signal => {
                signal.progress += signal.speed * signal.direction;
                
                // Remove signals that have traveled the full length
                if (signal.progress < -0.1 || signal.progress > 1.1) {
                    return false;
                }
                
                // Calculate signal position
                const signalX = fromNode.x + (toNode.x - fromNode.x) * signal.progress;
                const signalY = fromNode.y + (toNode.y - fromNode.y) * signal.progress;
                
                // Create blinking effect
                const blink = (Math.sin(time * 8 + signal.progress * 10) + 1) * 0.5;
                const opacity = signal.intensity * blink;
                
                // Draw green laser signal
                ctx.save();
                ctx.globalAlpha = opacity;
                
                // Signal glow
                const gradient = ctx.createRadialGradient(signalX, signalY, 0, signalX, signalY, 8);
                gradient.addColorStop(0, `rgba(${signalColorRGB}, 0.8)`);
                gradient.addColorStop(0.5, `rgba(${signalColorRGB}, 0.4)`);
                gradient.addColorStop(1, 'transparent');
                ctx.fillStyle = gradient;
                ctx.beginPath();
                ctx.arc(signalX, signalY, 8, 0, Math.PI * 2);
                ctx.fill();
                
                // Signal core
                ctx.fillStyle = `rgba(${signalColorRGB}, 0.9)`;
                ctx.beginPath();
                ctx.arc(signalX, signalY, 2, 0, Math.PI * 2);
                ctx.fill();
                
                ctx.restore();
                
                return true;
            });
        });
        
        // Update and draw nodes with reduced intensity
        nodes.forEach(node => {
            // Movement
            node.x += node.vx;
            node.y += node.vy;
            
            // Boundary collision
            if (node.x <= 0 || node.x >= canvas.width) node.vx *= -1;
            if (node.y <= 0 || node.y >= canvas.height) node.vy *= -1;
            
            // Keep in bounds
            node.x = Math.max(0, Math.min(canvas.width, node.x));
            node.y = Math.max(0, Math.min(canvas.height, node.y));
            
            // Pulse animation
            node.pulse += 0.02;
            const pulseSize = node.size + Math.sin(node.pulse) * 0.3;
            
            // Node glow with increased intensity
            const gradient = ctx.createRadialGradient(node.x, node.y, 0, node.x, node.y, pulseSize * 3);
            gradient.addColorStop(0, `rgba(${nodeColorRGB}, 0.4)`);
            gradient.addColorStop(1, 'transparent');
            ctx.beginPath();
            ctx.arc(node.x, node.y, pulseSize * 3, 0, Math.PI * 2);
            ctx.fillStyle = gradient;
            ctx.fill();
            
            // Node core
            ctx.beginPath();
            ctx.arc(node.x, node.y, pulseSize, 0, Math.PI * 2);
            ctx.fillStyle = `rgba(${nodeColorRGB}, 0.8)`;
            ctx.shadowColor = `rgba(${nodeColorRGB}, 0.9)`;
            ctx.shadowBlur = 8;
            ctx.fill();
        });
        
        requestAnimationFrame(animate);
    }
    
    animate();
    
    // Resize handler
    window.addEventListener('resize', () => {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
    });
}

// Navigation
function initNavigation() {
    const navToggle = document.getElementById('nav-toggle');
    const navMenu = document.getElementById('nav-menu');
    const navLinks = document.querySelectorAll('.nav-link');
    
    // Mobile menu toggle
    if (navToggle) {
        navToggle.addEventListener('click', () => {
            navMenu.classList.toggle('active');
            navToggle.classList.toggle('active');
        });
    }
    
    // Smooth scrolling for anchor links
    navLinks.forEach(link => {
        if (link.getAttribute('href').startsWith('#')) {
            link.addEventListener('click', (e) => {
                e.preventDefault();
                const targetId = link.getAttribute('href');
                const targetSection = document.querySelector(targetId);
                
                if (targetSection) {
                    targetSection.scrollIntoView({
                        behavior: 'smooth',
                        block: 'start'
                    });
                    
                    // Close mobile menu if open
                    navMenu.classList.remove('active');
                    navToggle.classList.remove('active');
                }
                
                // Update active link
                navLinks.forEach(l => l.classList.remove('active'));
                link.classList.add('active');
            });
        }
    });
    
    // Update active link on scroll
    window.addEventListener('scroll', () => {
        let current = '';
        const sections = document.querySelectorAll('section[id]');
        
        sections.forEach(section => {
            const sectionTop = section.offsetTop - 100;
            const sectionHeight = section.offsetHeight;
            if (window.scrollY >= sectionTop && window.scrollY < sectionTop + sectionHeight) {
                current = section.getAttribute('id');
            }
        });
        
        navLinks.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href') === `#${current}`) {
                link.classList.add('active');
            }
        });
    });
}

// Animations
function initAnimations() {
    // Intersection Observer for fade-in animations
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in-up');
            }
        });
    }, observerOptions);
    
    // Observe all cards and sections
    const elementsToAnimate = document.querySelectorAll('.card, .timeline-item, .section-header');
    elementsToAnimate.forEach(el => observer.observe(el));
    
    // Animate skill bars when they come into view
    const skillBars = document.querySelectorAll('.skill-progress');
    const skillObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const skillBar = entry.target;
                const percentage = skillBar.dataset.width;
                skillBar.style.width = percentage + '%';
            }
        });
    }, { threshold: 0.5 });
    
    skillBars.forEach(bar => skillObserver.observe(bar));
}

// Contact Form Handler
function initContactForm() {
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
        contactForm.addEventListener('submit', (e) => {
            e.preventDefault();
            
            // Get form data
            const formData = new FormData(contactForm);
            const data = {
                name: formData.get('name'),
                email: formData.get('email'),
                message: formData.get('message')
            };
            
            // Simple validation
            if (!data.name || !data.email || !data.message) {
                showNotification('Please fill in all fields.', 'error');
                return;
            }
            
            // Show success message
            showNotification('Thank you for your message! I\'ll get back to you soon.', 'success');
            contactForm.reset();
        });
    }
}

// Notification System
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    
    // Add styles
    Object.assign(notification.style, {
        position: 'fixed',
        top: '20px',
        right: '20px',
        padding: '1rem 1.5rem',
        borderRadius: '8px',
        color: 'white',
        zIndex: '10000',
        transform: 'translateX(100%)',
        transition: 'transform 0.3s ease'
    });
    
    // Set background color based on type
    const colors = {
        success: '#00ff64',
        error: '#ff4757',
        info: '#00d4ff'
    };
    notification.style.background = colors[type] || colors.info;
    
    document.body.appendChild(notification);
    
    // Animate in
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 100);
    
    // Auto remove
    setTimeout(() => {
        notification.style.transform = 'translateX(100%)';
        setTimeout(() => {
            document.body.removeChild(notification);
        }, 300);
    }, 3000);
}

// Initialize contact form when DOM is loaded
document.addEventListener('DOMContentLoaded', initContactForm);

// Theme Toggle
function initThemeToggle() {
    const themeToggle = document.getElementById('theme-toggle');
    const themeIcon = document.getElementById('theme-icon');
    const root = document.documentElement;
    
    // Load saved theme or default to dark
    const savedTheme = localStorage.getItem('theme') || 'dark';
    setTheme(savedTheme);
    
    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            const currentTheme = root.classList.contains('light-theme') ? 'light' : 'dark';
            const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            setTheme(newTheme);
            localStorage.setItem('theme', newTheme);
        });
    }
    
    function setTheme(theme) {
        if (theme === 'light') {
            root.classList.add('light-theme');
            if (themeIcon) {
                themeIcon.className = 'fas fa-moon';
            }
        } else {
            root.classList.remove('light-theme');
            if (themeIcon) {
                themeIcon.className = 'fas fa-sun';
            }
        }
    }
}