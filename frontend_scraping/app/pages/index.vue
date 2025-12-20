<template>
  <div class="min-h-screen bg-gradient-to-br from-gray-900 via-green-900 to-gray-900 relative pb-20 font-sans text-white">
    <!-- En-tête -->
    <header class="header">
      <div class="logo">
        <span class="icon">💬</span>
        <span class="title">QuoteScraper</span>
      </div>
      <div class="nav-buttons">
        <LanguageSwitcher />
        <button>👤</button>
      </div>
    </header>

    <!-- Contenu Principal -->
    <main class="main">
      <!-- Badge de Statut -->
      <div class="status-badge">
        {{ $t('home.system_ready') }}
      </div>

      <!-- Titre -->
      <div class="title-section">
        <h1 class="main-title">
          {{ $t('home.title_prefix') }}
        </h1>
        <h1 class="main-title green">
          {{ $t('home.title_suffix') }}
        </h1>
        <p class="subtitle">
          {{ $t('home.subtitle') }}
        </p>
      </div>

      <!-- Formulaire de Recherche -->
      <div class="search-section">
        <div class="search-container">
          <input 
            v-model="searchQuery"
            type="text" 
            :placeholder="$t('home.placeholder')"
            class="search-input"
          >
        </div>
        <button 
          @click="startScraping"
          class="start-button"
        >
          {{ $t('home.start_button') }}
        </button>
      </div>

      <!-- Sujets Tendance -->
      <div class="trending">
        <span class="trending-label">{{ $t('home.trending_label') }}</span>
        <button v-for="(label, key) in trendingTopics" :key="key" 
                @click="searchQuery = label"
                class="trending-button">
          {{ label }}
        </button>
      </div>

      <!-- Aperçu du Code -->
      <div class="code-preview">
        <div class="code-header">{{ $t('home.code_preview.header') }}</div>
        <div class="code-content">
          <div>module.exports = {</div>
          <div class="indent">{{ $t('home.code_preview.citations') }}: [],</div>
          <div class="indent">{{ $t('home.code_preview.auteurs') }}: [],</div>
          <div class="indent">{{ $t('home.code_preview.categories') }}: [],</div>
          <div class="indent">{{ $t('home.code_preview.metadata') }}: {</div>
          <div class="indent-2">{{ $t('home.code_preview.source') }}: "brainyquote.com",</div>
          <div class="indent-2">{{ $t('home.code_preview.extracted_at') }}: null,</div>
          <div class="indent-2">{{ $t('home.code_preview.total_quotes') }}: 0</div>
          <div class="indent">}</div>
          <div>};</div>
        </div>
      </div>
    </main>

    <!-- Pied de Page -->
    <footer class="footer">
      <div>{{ $t('home.footer.rights') }}</div>
      <div class="footer-links">
        <a href="#">{{ $t('home.footer.privacy') }}</a>
        <a href="#">{{ $t('home.footer.terms') }}</a>
      </div>
      <div>
        <span>⭐</span>
        <span>✉️</span>
      </div>
    </footer>
  </div>
</template>

<script setup>
const { translateTopicToEnglish } = useTranslation()
const { t } = useI18n()

const searchQuery = ref('')
const trendingTopics = computed(() => ({
  success: t('home.trending.success'),
  life: t('home.trending.life'),
  motivation: t('home.trending.motivation'),
  love: t('home.trending.love')
}))

const startScraping = () => {
  if (searchQuery.value.trim()) {
    // Traduire le sujet français en anglais pour le scraping
    const englishTopic = translateTopicToEnglish(searchQuery.value)
    // Passer le sujet original français et le sujet traduit
    navigateTo(`/scraping?query=${encodeURIComponent(englishTopic)}&original=${encodeURIComponent(searchQuery.value)}`)
  }
}
</script>

<style scoped>


.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1rem;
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
  gap: 0.5rem;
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
  padding: 2rem 1rem;
  gap: 1.5rem;
}

.status-badge {
  background: #059669;
  color: #d1fae5;
  padding: 0.5rem 1rem;
  border-radius: 9999px;
  font-size: 0.75rem;
  font-weight: 500;
}

.title-section {
  text-align: center;
  padding: 0 1rem;
}

.main-title {
  font-size: 1.75rem;
  font-weight: bold;
  margin: 0 0 0.5rem 0;
  line-height: 1.2;
}

.main-title.green {
  color: #10b981;
}

.subtitle {
  color: #d1d5db;
  font-size: 0.9rem;
  max-width: 28rem;
  margin: 0 auto;
}

.search-section {
  width: 100%;
  max-width: 32rem;
  padding: 0 1rem;
  box-sizing: border-box;
}

.search-container {
  position: relative;
  margin-bottom: 1rem;
}

.search-input {
  width: 100%;
  padding: 1rem;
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
  font-size: 1rem;
}

.start-button:hover {
  background: #047857;
}

.trending {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  align-items: center;
  justify-content: center;
  padding: 0 1rem;
}

.trending-label {
  color: #9ca3af;
  font-size: 0.75rem;
  width: 100%;
  text-align: center;
  margin-bottom: 0.25rem;
}

.trending-button {
  background: #374151;
  color: #d1d5db;
  border: none;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.75rem;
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
  padding: 1rem;
  font-family: 'Courier New', monospace;
  font-size: 0.7rem;
  margin: 0 1rem;
  box-sizing: border-box;
  overflow-x: auto;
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
  padding: 1rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.75rem;
  color: #9ca3af;
  text-align: center;
}

.footer-links {
  display: flex;
  gap: 1rem;
  flex-wrap: wrap;
  justify-content: center;
}

.footer-links a {
  color: #9ca3af;
  text-decoration: none;
}

.footer-links a:hover {
  color: white;
}

/* Tablet */
@media (min-width: 640px) {
  .header {
    padding: 1.5rem;
  }
  
  .main {
    padding: 3rem 1.5rem;
    gap: 2rem;
  }
  
  .main-title {
    font-size: 2.5rem;
  }
  
  .subtitle {
    font-size: 1rem;
  }
  
  .status-badge {
    font-size: 0.875rem;
  }
  
  .trending-label {
    width: auto;
    font-size: 0.875rem;
    margin-right: 1rem;
    margin-bottom: 0;
  }
  
  .trending-button {
    font-size: 0.875rem;
  }
  
  .code-preview {
    padding: 1.5rem;
    font-size: 0.875rem;
  }
  
  .footer {
    flex-direction: row;
    justify-content: space-between;
    padding: 1.5rem;
  }
}

/* Desktop */
@media (min-width: 1024px) {
  .main {
    padding: 5rem 1.5rem;
  }
  
  .main-title {
    font-size: 3rem;
  }
  
  .subtitle {
    font-size: 1.125rem;
  }
  
  .nav-buttons {
    gap: 1rem;
  }
}
</style>
