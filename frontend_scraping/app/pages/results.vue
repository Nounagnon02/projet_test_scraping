<template>
  <div class="min-h-screen bg-gradient-to-br from-gray-900 via-green-900 to-gray-900">
    <!-- Header -->
    <header class="flex items-center justify-between p-4 sm:p-6">
      <div class="flex items-center space-x-2">
        <div class="text-green-400 text-xl sm:text-2xl">💬</div>
        <span class="text-base sm:text-xl font-bold text-white">QuoteScraper</span>
      </div>
      <div class="flex items-center space-x-2 sm:space-x-4">
        <LanguageSwitcher />
        <button @click="navigateTo('/')" class="p-1.5 sm:p-2 text-gray-400 hover:text-white">🏠</button>
        <button class="w-8 h-8 sm:w-10 sm:h-10 rounded-full bg-gray-700 flex items-center justify-center">
          <span class="text-white text-sm sm:text-base">👤</span>
        </button>
      </div>
    </header>

    <!-- Main Content -->
    <main class="max-w-6xl mx-auto px-4 sm:px-6 py-6 sm:py-8">
      <!-- Loading State -->
      <div v-if="loading" class="text-center text-white">
        <div class="text-2xl mb-4">{{ $t('results.loading') }}</div>
        <div class="animate-spin w-16 h-16 border-4 border-green-500 border-t-transparent rounded-full mx-auto"></div>
      </div>

      <!-- Error State -->
      <div v-else-if="error" class="bg-red-900 text-red-100 rounded-lg p-6 text-center">
        <div class="text-4xl mb-4">⚠️</div>
        <h2 class="text-2xl font-bold mb-2">{{ $t('results.error_title') }}</h2>
        <p>{{ error }}</p>
        <button @click="navigateTo('/')" class="mt-4 bg-red-700 hover:bg-red-800 text-white px-6 py-2 rounded-lg">
          {{ $t('results.return_home') }}
        </button>
      </div>

      <!-- Success State -->
      <div v-else>
        <!-- Success Header -->
        <div class="text-center mb-6 sm:mb-8">
          <div class="flex items-center justify-center mb-3 sm:mb-4">
            <div class="w-12 h-12 sm:w-16 sm:h-16 bg-green-600 rounded-full flex items-center justify-center">
              <svg class="w-6 h-6 sm:w-8 sm:h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
              </svg>
            </div>
          </div>
          <h1 class="text-2xl sm:text-4xl font-bold text-white mb-2">{{ $t('results.scraping_completed') }}</h1>
          <p class="text-gray-300 text-sm sm:text-base px-2">{{ $t('results.scraped_message', { count: quotes.length, topic: originalTopic }) }}</p>
          <p v-if="translating" class="text-yellow-400 text-xs sm:text-sm mt-2">{{ $t('results.translating') }}</p>
          <p v-else-if="isTranslated" class="text-green-400 text-xs sm:text-sm mt-2">{{ $t('results.translated_success') }}</p>
        </div>

        <!-- Progress Summary -->
        <div class="bg-gray-800 rounded-lg p-4 sm:p-6 mb-6 sm:mb-8">
          <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between mb-4 gap-2 sm:gap-0">
            <div>
              <div class="text-white font-semibold text-sm sm:text-base">{{ $t('results.progress_label') }}</div>
              <div class="text-gray-400 text-xs sm:text-sm break-all">{{ $t('results.target_label') }}: brainyquote.com/topics/{{ topic }}</div>
            </div>
            <div class="text-2xl sm:text-4xl font-bold text-green-400">100%</div>
          </div>
          <div class="w-full bg-gray-700 rounded-full h-2 sm:h-3 mb-4">
            <div class="bg-green-500 h-2 sm:h-3 rounded-full w-full"></div>
          </div>
          <div class="flex flex-col sm:flex-row items-start sm:items-center justify-between text-xs sm:text-sm gap-2 sm:gap-0">
            <span class="text-gray-400">{{ quotes.length }} {{ $t('results.stats.quotes').toLowerCase() }}</span>
            <div class="flex items-center space-x-2 text-green-400">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
              </svg>
              <span>{{ $t('results.completed_label') }}</span>
            </div>
          </div>
        </div>

        <!-- Stats Cards -->
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 sm:gap-6 mb-6 sm:mb-8">
          <div class="bg-gray-800 rounded-lg p-4 sm:p-6">
            <div class="flex items-center space-x-3">
              <div class="w-10 h-10 sm:w-12 sm:h-12 bg-blue-600 rounded-lg flex items-center justify-center flex-shrink-0">
                <span class="text-xl sm:text-2xl">💬</span>
              </div>
              <div>
                <div class="text-gray-400 text-xs sm:text-sm">{{ $t('results.stats.quotes') }}</div>
                <div class="text-2xl sm:text-3xl font-bold text-white">{{ quotes.length }}</div>
              </div>
            </div>
          </div>
          <div class="bg-gray-800 rounded-lg p-4 sm:p-6">
            <div class="flex items-center space-x-3">
              <div class="w-10 h-10 sm:w-12 sm:h-12 bg-purple-600 rounded-lg flex items-center justify-center flex-shrink-0">
                <span class="text-xl sm:text-2xl">👥</span>
              </div>
              <div>
                <div class="text-gray-400 text-xs sm:text-sm">{{ $t('results.stats.unique_authors') }}</div>
                <div class="text-2xl sm:text-3xl font-bold text-white">{{ uniqueAuthors }}</div>
              </div>
            </div>
          </div>
          <div class="bg-gray-800 rounded-lg p-4 sm:p-6">
            <div class="flex items-center space-x-3">
              <div class="w-10 h-10 sm:w-12 sm:h-12 bg-pink-600 rounded-lg flex items-center justify-center flex-shrink-0">
                <span class="text-xl sm:text-2xl">🖼️</span>
              </div>
              <div>
                <div class="text-gray-400 text-xs sm:text-sm">{{ $t('results.stats.images') }}</div>
                <div class="text-2xl sm:text-3xl font-bold text-white">{{ quotesWithImages }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Action Buttons -->
        <div class="flex flex-col sm:flex-row justify-center gap-3 sm:gap-4 mb-6 sm:mb-8 px-2 sm:px-0">
          <button 
            @click="downloadCSV" 
            class="bg-green-600 hover:bg-green-700 text-white font-medium py-2.5 sm:py-3 px-4 sm:px-8 rounded-lg transition-colors duration-200 flex items-center justify-center space-x-2 text-sm sm:text-base"
          >
            <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path>
            </svg>
            <span>{{ $t('results.buttons.download_csv') }}</span>
          </button>
          <button 
            @click="downloadJSON"
            class="bg-blue-600 hover:bg-blue-700 text-white font-medium py-2.5 sm:py-3 px-4 sm:px-8 rounded-lg transition-colors duration-200 flex items-center justify-center space-x-2 text-sm sm:text-base"
          >
            <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path>
            </svg>
            <span>{{ $t('results.buttons.download_json') }}</span>
          </button>
          <button 
            @click="newScraping"
            class="bg-gray-700 hover:bg-gray-600 text-white font-medium py-2.5 sm:py-3 px-4 sm:px-8 rounded-lg transition-colors duration-200 flex items-center justify-center space-x-2 text-sm sm:text-base"
          >
            <svg class="w-4 h-4 sm:w-5 sm:h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path>
            </svg>
            <span>{{ $t('results.buttons.new_scraping') }}</span>
          </button>
        </div>

        <!-- Data Preview -->
        <div class="bg-gray-800 rounded-lg p-4 sm:p-6">
          <div class="flex items-center justify-between mb-4 sm:mb-6">
            <h2 class="text-lg sm:text-xl font-bold text-white">{{ $t('results.data_preview', { count: Math.min(6, quotes.length) }) }}</h2>
          </div>

          <!-- Quote Cards -->
          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 sm:gap-6">
            <div v-for="(quote, index) in quotes.slice(0, 6)" :key="index" class="bg-gray-700 rounded-lg p-4 sm:p-6">
              <div class="flex items-start space-x-3 sm:space-x-4 mb-3 sm:mb-4">
                <div v-if="quote.image_url" class="w-10 h-10 sm:w-12 sm:h-12 rounded-full overflow-hidden bg-gray-600 flex-shrink-0">
                  <img :src="quote.image_url" :alt="quote.author" class="w-full h-full object-cover">
                </div>
                <div v-else class="w-10 h-10 sm:w-12 sm:h-12 rounded-full bg-gradient-to-br from-green-400 to-blue-500 flex items-center justify-center text-white font-bold text-sm sm:text-base flex-shrink-0">
                  {{ quote.author.charAt(0) }}
                </div>
                <div class="min-w-0">
                  <div class="font-semibold text-white text-sm sm:text-base truncate">{{ quote.author }}</div>
                  <div class="text-gray-400 text-xs sm:text-sm truncate">{{ quote.topic }}</div>
                </div>
              </div>
              <blockquote class="text-gray-300 text-xs sm:text-sm italic mb-3 sm:mb-4 line-clamp-4">
                "{{ quote.text }}"
              </blockquote>
              <div class="flex items-center justify-between">
                <a :href="quote.quote_link" target="_blank" class="bg-green-600 text-green-100 px-2 py-1 rounded text-xs hover:bg-green-700">
                  {{ $t('results.buttons.view_quote') }}
                </a>
                <button @click="copyQuote(quote.text)" class="text-gray-400 hover:text-white p-1">
                  <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"></path>
                  </svg>
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
const route = useRoute()
const api = useScrapingAPI()
const { translateQuotesToFrench } = useTranslation()
const { locale } = useI18n()

// Topic anglais pour l'API
const topic = ref(route.query.topic || 'motivational')
// Topic français pour l'affichage
const originalTopic = ref(route.query.original || route.query.topic || 'motivational')

const quotes = ref([])
const loading = ref(true)
const translating = ref(false)
const isTranslated = ref(false)
const error = ref(null)

const uniqueAuthors = computed(() => {
  return new Set(quotes.value.map(q => q.author)).size
})

const quotesWithImages = computed(() => {
  return quotes.value.filter(q => q.image_url).length
})

const fetchResults = async () => {
  try {
    loading.value = true
    const response = await api.downloadData(topic.value, 'json')
    quotes.value = response.data || []
    error.value = null
    
    // Traduire automatiquement si on est en français
    if (locale.value === 'fr' && quotes.value.length > 0) {
      // Limité à 20 pour ne pas surcharger API
      await translateQuotes()
    }
  } catch (err) {
    error.value = `Impossible de charger les résultats : ${err.message}`
    quotes.value = []
  } finally {
    loading.value = false
  }
}

const translateQuotes = async () => {
  if (isTranslated.value || quotes.value.length === 0) return
  
  try {
    translating.value = true
    const toTranslate = quotes.value.slice(0, 20) // Traduire seulement les 20 premiers
    const translated = await translateQuotesToFrench(toTranslate)
    
    // Mettre à jour les citations traduites
    quotes.value = [
      ...translated,
      ...quotes.value.slice(20)
    ]
    
    isTranslated.value = true
  } catch (err) {
    console.error('Erreur de traduction:', err)
  } finally {
    translating.value = false
  }
}

// Observer le changement de langue
watch(locale, async (newLocale) => {
  if (newLocale === 'fr' && !isTranslated.value) {
    await translateQuotes()
  }
  // Optionnel: Revenir à l'anglais si on change pour 'en' ? 
  // Pour l'instant on garde traduit si c'est fait, car on a écrasé le texte
  // Pour faire mieux, il faudrait garder le texte original séparément pour tous les items.
  // Mais la demande est simple: "Si en FR, traduire".
})

const downloadCSV = async () => {
  try {
    const response = await api.downloadData(topic.value, 'csv')
    const blob = new Blob([response.data], { type: 'text/csv' })
    const url = window.URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `${originalTopic.value}_citations.csv`
    a.click()
    window.URL.revokeObjectURL(url)
  } catch (err) {
    alert(`Erreur lors du téléchargement CSV: ${err.message}`)
  }
}

const downloadJSON = async () => {
  try {
    const response = await api.downloadData(topic.value, 'json')
    const blob = new Blob([JSON.stringify(response.data, null, 2)], { type: 'application/json' })
    const url = window.URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `${originalTopic.value}_citations.json`
    a.click()
    window.URL.revokeObjectURL(url)
  } catch (err) {
    alert(`Erreur lors du téléchargement JSON: ${err.message}`)
  }
}

const copyQuote = (text) => {
  navigator.clipboard.writeText(text)
  alert(t('results.buttons.copy_success'))
}

const newScraping = () => {
  navigateTo('/')
}

onMounted(() => {
  fetchResults()
})
</script>