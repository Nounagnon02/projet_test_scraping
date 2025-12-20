<template>
  <div class="container">
    <!-- Header -->
    <header class="header">
      <div class="logo">
        <span class="icon">💬</span>
        <span class="title">QuoteScraper</span>
      </div>
      <div class="nav-buttons">
        <button>⚙️</button>
        <button>📤</button>
        <button>👤</button>
      </div>
    </header>

    <!-- Main Content -->
    <main class="main">
      <!-- Status Badge -->
      <div class="status-badge">
        SYSTEM READY
      </div>

      <!-- Title -->
      <div class="title-section">
        <h1 class="main-title">
          Extract wisdom from
        </h1>
        <h1 class="main-title green">
          BrainyQuote
        </h1>
        <p class="subtitle">
          Enter a topic, author, or paste a direct URL below to begin
          extracting structured quotes instantly.
        </p>
      </div>

      <!-- Search Form -->
      <div class="search-section">
        <div class="search-container">
          <input 
            v-model="searchQuery"
            type="text" 
            placeholder="Search for 'Success' or paste a URL..."
            class="search-input"
          >
        </div>
        <button 
          @click="startScraping"
          class="start-button"
        >
          Démarrer →
        </button>
      </div>

      <!-- Trending Topics -->
      <div class="trending">
        <span class="trending-label">TRENDING:</span>
        <button v-for="topic in trendingTopics" :key="topic" 
                @click="searchQuery = topic"
                class="trending-button">
          {{ topic }}
        </button>
      </div>

      <!-- Code Preview -->
      <div class="code-preview">
        <div class="code-header">Waiting for input stream...</div>
        <div class="code-content">
          <div>module.exports = {</div>
          <div class="indent">quotes: [],</div>
          <div class="indent">authors: [],</div>
          <div class="indent">categories: [],</div>
          <div class="indent">metadata: {</div>
          <div class="indent-2">source: "brainyquote.com",</div>
          <div class="indent-2">extracted_at: null,</div>
          <div class="indent-2">total_quotes: 0</div>
          <div class="indent">}</div>
          <div>};</div>
        </div>
      </div>
    </main>

    <!-- Footer -->
    <footer class="footer">
      <div>© 2024 Quote Scraper. All rights reserved.</div>
      <div class="footer-links">
        <a href="#">Privacy Policy</a>
        <a href="#">Terms of Service</a>
        <a href="#">API Docs</a>
      </div>
      <div>
        <span>⭐</span>
        <span>✉️</span>
      </div>
    </footer>
  </div>
</template>

<script setup>
const searchQuery = ref('')
const trendingTopics = ['Success', 'Life', 'Innovation', 'Technology']

const startScraping = () => {
  if (searchQuery.value.trim()) {
    navigateTo(`/scraping?query=${encodeURIComponent(searchQuery.value)}`)
  }
}
</script>

<style scoped>
.container {
  min-height: 100vh;
  background: linear-gradient(135deg, #1f2937 0%, #065f46 50%, #1f2937 100%);
  color: white;
  font-family: system-ui, -apple-system, sans-serif;
  position: relative;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1.5rem;
}

.logo {
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.icon {
  font-size: 1.5rem;
  color: #10b981;
}

.title {
  font-size: 1.25rem;
  font-weight: bold;
}

.nav-buttons {
  display: flex;
  gap: 1rem;
}

.nav-buttons button {
  background: none;
  border: none;
  color: #9ca3af;
  font-size: 1.2rem;
  cursor: pointer;
  padding: 0.5rem;
}

.nav-buttons button:hover {
  color: white;
}

.main {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: 5rem 1.5rem;
  gap: 2rem;
}

.status-badge {
  background: #059669;
  color: #d1fae5;
  padding: 0.5rem 1rem;
  border-radius: 9999px;
  font-size: 0.875rem;
  font-weight: 500;
}

.title-section {
  text-align: center;
}

.main-title {
  font-size: 3rem;
  font-weight: bold;
  margin: 0 0 1rem 0;
}

.main-title.green {
  color: #10b981;
}

.subtitle {
  color: #d1d5db;
  font-size: 1.125rem;
  max-width: 28rem;
  margin: 0;
}

.search-section {
  width: 100%;
  max-width: 32rem;
}

.search-container {
  position: relative;
  margin-bottom: 1rem;
}

.search-input {
  width: 100%;
  padding: 1rem 1rem 1rem 1rem;
  background: #374151;
  border: 1px solid #4b5563;
  border-radius: 0.5rem;
  color: white;
  font-size: 1rem;
  box-sizing: border-box;
}

.search-input::placeholder {
  color: #9ca3af;
}

.search-input:focus {
  outline: none;
  border-color: #10b981;
  box-shadow: 0 0 0 2px rgba(16, 185, 129, 0.2);
}

.start-button {
  background: #059669;
  color: white;
  border: none;
  padding: 0.75rem 2rem;
  border-radius: 0.5rem;
  font-weight: 500;
  cursor: pointer;
  transition: background-color 0.2s;
  width: 100%;
}

.start-button:hover {
  background: #047857;
}

.trending {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  align-items: center;
}

.trending-label {
  color: #9ca3af;
  font-size: 0.875rem;
  margin-right: 1rem;
}

.trending-button {
  background: #374151;
  color: #d1d5db;
  border: none;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.875rem;
  cursor: pointer;
  transition: background-color 0.2s;
}

.trending-button:hover {
  background: #4b5563;
}

.code-preview {
  width: 100%;
  max-width: 56rem;
  background: #374151;
  border-radius: 0.5rem;
  padding: 1.5rem;
  font-family: 'Courier New', monospace;
  font-size: 0.875rem;
}

.code-header {
  color: #9ca3af;
  margin-bottom: 0.5rem;
}

.code-content {
  color: #10b981;
}

.indent {
  margin-left: 1rem;
}

.indent-2 {
  margin-left: 2rem;
}

.footer {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 1.5rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.875rem;
  color: #9ca3af;
}

.footer-links {
  display: flex;
  gap: 1rem;
}

.footer-links a {
  color: #9ca3af;
  text-decoration: none;
}

.footer-links a:hover {
  color: white;
}
</style>
