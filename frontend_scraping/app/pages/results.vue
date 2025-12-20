<template>
  <div class="min-h-screen bg-gradient-to-br from-gray-900 via-green-900 to-gray-900">
    <!-- Header -->
    <header class="flex items-center justify-between p-6">
      <div class="flex items-center space-x-2">
        <div class="text-green-400 text-2xl">💬</div>
        <span class="text-xl font-bold text-white">QuoteScraper</span>
      </div>
      <div class="flex items-center space-x-4">
        <button @click="navigateTo('/')" class="p-2 text-gray-400 hover:text-white">🏠</button>
        <button class="w-10 h-10 rounded-full bg-gray-700 flex items-center justify-center">
          <span class="text-white">👤</span>
        </button>
      </div>
    </header>

    <!-- Main Content -->
    <main class="max-w-6xl mx-auto px-6 py-8">
      <!-- Loading State -->
      <div v-if="loading" class="text-center text-white">
        <div class="text-2xl mb-4">Chargement des résultats...</div>
        <div class="animate-spin w-16 h-16 border-4 border-green-500 border-t-transparent rounded-full mx-auto"></div>
      </div>

      <!-- Error State -->
      <div v-else-if="error" class="bg-red-900 text-red-100 rounded-lg p-6 text-center">
        <div class="text-4xl mb-4">⚠️</div>
        <h2 class="text-2xl font-bold mb-2">Erreur</h2>
        <p>{{ error }}</p>
        <button @click="navigateTo('/')" class="mt-4 bg-red-700 hover:bg-red-800 text-white px-6 py-2 rounded-lg">
          Retour à l'accueil
        </button>
      </div>

      <!-- Success State -->
      <div v-else>
        <!-- Success Header -->
        <div class="text-center mb-8">
          <div class="flex items-center justify-center mb-4">
            <div class="w-16 h-16 bg-green-600 rounded-full flex items-center justify-center">
              <svg class="w-8 h-8 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
              </svg>
            </div>
          </div>
          <h1 class="text-4xl font-bold text-white mb-2">Scraping terminé</h1>
          <p class="text-gray-300">{{ quotes.length }} citations extraites avec succès pour "{{ topic }}"</p>
        </div>

        <!-- Progress Summary -->
        <div class="bg-gray-800 rounded-lg p-6 mb-8">
          <div class="flex items-center justify-between mb-4">
            <div>
              <div class="text-white font-semibold">Progression</div>
              <div class="text-gray-400 text-sm">Cible: brainyquote.com/topics/{{ topic }}</div>
            </div>
            <div class="text-4xl font-bold text-green-400">100%</div>
          </div>
          <div class="w-full bg-gray-700 rounded-full h-3 mb-4">
            <div class="bg-green-500 h-3 rounded-full w-full"></div>
          </div>
          <div class="flex items-center justify-between text-sm">
            <span class="text-gray-400">{{ quotes.length }} citations extraites</span>
            <div class="flex items-center space-x-2 text-green-400">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 13l4 4L19 7"></path>
              </svg>
              <span>Terminé</span>
            </div>
          </div>
        </div>

        <!-- Stats Cards -->
        <div class="grid grid-cols-3 gap-6 mb-8">
          <div class="bg-gray-800 rounded-lg p-6">
            <div class="flex items-center space-x-3 mb-4">
              <div class="w-12 h-12 bg-blue-600 rounded-lg flex items-center justify-center">
                <span class="text-2xl">💬</span>
              </div>
              <div>
                <div class="text-gray-400 text-sm">Citations</div>
                <div class="text-3xl font-bold text-white">{{ quotes.length }}</div>
              </div>
            </div>
          </div>
          <div class="bg-gray-800 rounded-lg p-6">
            <div class="flex items-center space-x-3 mb-4">
              <div class="w-12 h-12 bg-purple-600 rounded-lg flex items-center justify-center">
                <span class="text-2xl">👥</span>
              </div>
              <div>
                <div class="text-gray-400 text-sm">Auteurs uniques</div>
                <div class="text-3xl font-bold text-white">{{ uniqueAuthors }}</div>
              </div>
            </div>
          </div>
          <div class="bg-gray-800 rounded-lg p-6">
            <div class="flex items-center space-x-3 mb-4">
              <div class="w-12 h-12 bg-pink-600 rounded-lg flex items-center justify-center">
                <span class="text-2xl">🖼️</span>
              </div>
              <div>
                <div class="text-gray-400 text-sm">Images</div>
                <div class="text-3xl font-bold text-white">{{ quotesWithImages }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- Action Buttons -->
        <div class="flex justify-center space-x-4 mb-8">
          <button 
            @click="downloadCSV" 
            class="bg-green-600 hover:bg-green-700 text-white font-medium py-3 px-8 rounded-lg transition-colors duration-200 flex items-center space-x-2"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path>
            </svg>
            <span>Télécharger CSV</span>
          </button>
          <button 
            @click="downloadJSON"
            class="bg-blue-600 hover:bg-blue-700 text-white font-medium py-3 px-8 rounded-lg transition-colors duration-200 flex items-center space-x-2"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"></path>
            </svg>
            <span>Télécharger JSON</span>
          </button>
          <button 
            @click="newScraping"
            class="bg-gray-700 hover:bg-gray-600 text-white font-medium py-3 px-8 rounded-lg transition-colors duration-200 flex items-center space-x-2"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15"></path>
            </svg>
            <span>Nouveau scraping</span>
          </button>
        </div>

        <!-- Data Preview -->
        <div class="bg-gray-800 rounded-lg p-6">
          <div class="flex items-center justify-between mb-6">
            <h2 class="text-xl font-bold text-white">Aperçu des données ({{ Math.min(6, quotes.length) }} premières citations)</h2>
          </div>

          <!-- Quote Cards -->
          <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            <div v-for="(quote, index) in quotes.slice(0, 6)" :key="index" class="bg-gray-700 rounded-lg p-6">
              <div class="flex items-start space-x-4 mb-4">
                <div v-if="quote.image_url" class="w-12 h-12 rounded-full overflow-hidden bg-gray-600">
                  <img :src="quote.image_url" :alt="quote.author" class="w-full h-full object-cover">
                </div>
                <div v-else class="w-12 h-12 rounded-full bg-gradient-to-br from-green-400 to-blue-500 flex items-center justify-center text-white font-bold">
                  {{ quote.author.charAt(0) }}
                </div>
                <div>
                  <div class="font-semibold text-white">{{ quote.author }}</div>
                  <div class="text-gray-400 text-sm">{{ quote.topic }}</div>
                </div>
              </div>
              <blockquote class="text-gray-300 text-sm italic mb-4">
                "{{ quote.text }}"
              </blockquote>
              <div class="flex items-center justify-between">
                <a :href="quote.quote_link" target="_blank" class="bg-green-600 text-green-100 px-2 py-1 rounded text-xs hover:bg-green-700">
                  Voir la citation
                </a>
                <button @click="copyQuote(quote.text)" class="text-gray-400 hover:text-white">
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

const topic = ref(route.query.topic || 'motivational')
const quotes = ref([])
const loading = ref(true)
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
  } catch (err) {
    error.value = `Impossible de charger les résultats : ${err.message}`
    quotes.value = []
  } finally {
    loading.value = false
  }
}

const downloadCSV = async () => {
  try {
    const response = await api.downloadData(topic.value, 'csv')
    const blob = new Blob([response.data], { type: 'text/csv' })
    const url = window.URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `${topic.value}_quotes.csv`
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
    a.download = `${topic.value}_quotes.json`
    a.click()
    window.URL.revokeObjectURL(url)
  } catch (err) {
    alert(`Erreur lors du téléchargement JSON: ${err.message}`)
  }
}

const copyQuote = (text) => {
  navigator.clipboard.writeText(text)
  alert('Citation copiée!')
}

const newScraping = () => {
  navigateTo('/')
}

onMounted(() => {
  fetchResults()
})
</script>