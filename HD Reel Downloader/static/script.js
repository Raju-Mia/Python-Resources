// Platform detection patterns
const platforms = {
  youtube: {
    name: "YouTube",
    patterns: [
      /(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/shorts\/)/i,
    ],
    icon: "bi-youtube",
  },
  facebook: {
    name: "Facebook",
    patterns: [
      /facebook\.com\/.*\/videos\//i,
      /facebook\.com\/reel\//i,
      /facebook\.com\/share\/v\//i,
      /fb\.watch\//i,
      /facebook\.com\/watch/i,
    ],
    icon: "bi-facebook",
  },
  instagram: {
    name: "Instagram",
    patterns: [
      /instagram\.com\/p\//i,
      /instagram\.com\/reel\//i,
      /instagram\.com\/tv\//i,
    ],
    icon: "bi-instagram",
  },
};

// API Base URL
const API_BASE_URL = window.location.origin + '/api';

// DOM Elements
const downloadForm = document.getElementById("downloadForm");
const videoUrlInput = document.getElementById("videoUrl");
const downloadBtn = document.getElementById("downloadBtn");
const platformDetected = document.getElementById("platformDetected");
const platformName = document.getElementById("platformName");
const progressContainer = document.getElementById("progressContainer");
const progressBar = document.getElementById("progressBar");
const progressPercent = document.getElementById("progressPercent");
const successMessage = document.getElementById("successMessage");
const errorMessage = document.getElementById("errorMessage");
const errorText = document.getElementById("errorText");

// Detect platform from URL
function detectPlatform(url) {
  for (const [key, platform] of Object.entries(platforms)) {
    for (const pattern of platform.patterns) {
      if (pattern.test(url)) {
        return platform;
      }
    }
  }
  return null;
}

// Show platform detection
videoUrlInput.addEventListener("input", function () {
  const url = this.value.trim();

  if (url.length > 10) {
    const platform = detectPlatform(url);

    if (platform) {
      platformName.textContent = platform.name;
      platformDetected.classList.remove("d-none");
    } else {
      platformDetected.classList.add("d-none");
    }
  } else {
    platformDetected.classList.add("d-none");
  }

  // Hide messages when user types
  hideAllMessages();
});

// Hide all messages
function hideAllMessages() {
  progressContainer.classList.add("d-none");
  successMessage.classList.add("d-none");
  errorMessage.classList.add("d-none");
}

// Update progress bar
function updateProgress(percent) {
  progressBar.style.width = percent + "%";
  progressPercent.textContent = percent + "%";
}

// Get CSRF token from cookie
function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== '') {
    const cookies = document.cookie.split(';');
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      if (cookie.substring(0, name.length + 1) === (name + '=')) {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}

// Download video using Django API
async function downloadVideo(url, platform) {
  try {
    // Show progress
    hideAllMessages();
    progressContainer.classList.remove("d-none");
    updateProgress(10);

    // Disable button
    downloadBtn.disabled = true;
    downloadBtn.innerHTML =
      '<span class="spinner-border spinner-border-sm me-2"></span>Processing...';

    updateProgress(90);

    // Call Django API to download video
    const response = await fetch(`${API_BASE_URL}/download/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken'),
      },
      body: JSON.stringify({ url: url })
    });

    updateProgress(60);

    if (!response.ok) {
      const errorData = await response.json();
      throw new Error(errorData.error || 'Failed to download video');
    }

    updateProgress(90);

    // Get the blob from response
    const blob = await response.blob();
    
    // Get filename from Content-Disposition header
    const contentDisposition = response.headers.get('Content-Disposition');
    let filename = `${platform.name}_video_HD.mp4`;
    
    if (contentDisposition) {
      const filenameMatch = contentDisposition.match(/filename="?(.+)"?/i);
      if (filenameMatch) {
        filename = filenameMatch[1];
      }
    }

    updateProgress(100);

    // Show success message
    progressContainer.classList.add("d-none");
    successMessage.classList.remove("d-none");

    // Trigger download
    setTimeout(() => {
      const downloadUrl = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = downloadUrl;
      link.download = filename;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(downloadUrl);
    }, 500);

    // Reset form after 3 seconds
    setTimeout(() => {
      resetForm();
    }, 3000);

  } catch (error) {
    console.error("Download error:", error);
    showError(error.message || "An error occurred while processing your request. Please try again.");
  }
}

// Show error message
function showError(message) {
  hideAllMessages();
  errorText.textContent = message;
  errorMessage.classList.remove("d-none");
  downloadBtn.disabled = false;
  downloadBtn.innerHTML =
    '<i class="bi bi-download me-2"></i>Download HD Video';
}

// Reset form
function resetForm() {
  videoUrlInput.value = "";
  platformDetected.classList.add("d-none");
  hideAllMessages();
  downloadBtn.disabled = false;
  downloadBtn.innerHTML =
    '<i class="bi bi-download me-2"></i>Download HD Video';
}

// Form submission handler
downloadForm.addEventListener("submit", async function (e) {
  e.preventDefault();

  const url = videoUrlInput.value.trim();

  // Validate URL
  if (!url) {
    showError("Please enter a video URL");
    return;
  }

  // Detect platform
  const platform = detectPlatform(url);

  if (!platform) {
    showError(
      "Unsupported platform. Please use YouTube, Facebook, or Instagram video links."
    );
    return;
  }

  // Validate URL format
  try {
    new URL(url);
  } catch (e) {
    showError("Please enter a valid URL");
    return;
  }

  // Download video
  await downloadVideo(url, platform);
});

// Smooth scroll for navigation links
document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
  anchor.addEventListener("click", function (e) {
    e.preventDefault();
    const target = document.querySelector(this.getAttribute("href"));
    if (target) {
      target.scrollIntoView({
        behavior: "smooth",
        block: "start",
      });
    }
  });
});

// Add animation on scroll
const observerOptions = {
  threshold: 0.1,
  rootMargin: "0px 0px -50px 0px",
};

const observer = new IntersectionObserver(function (entries) {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.style.opacity = "1";
      entry.target.style.transform = "translateY(0)";
    }
  });
}, observerOptions);

// Observe feature items and platform cards
document.querySelectorAll(".feature-item, .platform-card").forEach((el) => {
  el.style.opacity = "0";
  el.style.transform = "translateY(20px)";
  el.style.transition = "all 0.6s ease";
  observer.observe(el);
});

// Console message
console.log(
  "%c🎥 Video Downloader Ready!",
  "color: #6366f1; font-size: 20px; font-weight: bold;"
);
console.log(
  "%c✅ Connected to Django Backend API",
  "color: #10b981; font-size: 14px; font-weight: bold;"
);
