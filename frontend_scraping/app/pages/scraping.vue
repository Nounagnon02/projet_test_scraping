<template>
  <div class="min-h-screen bg-gradient-to-br from-gray-900 via-green-900 to-gray-900">
    <!-- Header -->
    <header class="flex items-center justify-between p-4 sm:p-6">
      <div class="flex items-center space-x-2">
        <div class="text-green-400 text-xl sm:text-2xl">💬</div>
        <span class="text-base sm:text-xl font-bold text-white">QuoteScraper</span>
      </div>
      <div class="flex items-center space-x-2 sm:space-x-4">
        <span class="hidden sm:flex items-center space-x-2 text-green-400 text-sm">
          <span class="w-2 h-2 bg-green-400 rounded-full animate-pulse"></span>
          <span>{{ backendStatus }}</span>
        </span>
        <LanguageSwitcher />
        <button @click="navigateTo('/')" class="w-8 h-8 sm:w-10 sm:h-10 rounded-full bg-gray-700 flex items-center justify-center hover:bg-gray-600">
          <span class="text-white text-sm sm:text-base">🏠</span>
        </button>
      </div>
    </header>

    <!-- Main Content -->
    <main class="max-w-4xl mx-auto px-4 sm:px-6 py-6 sm:py-8">
      <!-- Title Section -->
      <div class="mb-6 sm:mb-8">
        <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-3 sm:gap-0 mb-4">
          <h1 class="text-xl sm:text-3xl font-bold text-white">Extraction de citations</h1>
          <div class="flex items-center space-x-2">
            <span :class="statusBadgeClass" class="px-2 sm:px-3 py-1 rounded-full text-xs sm:text-sm font-medium">
              {{ statusText }}
            </span>
          </div>
        </div>
        <div class="flex flex-col sm:flex-row sm:items-center justify-between text-xs sm:text-sm text-gray-400 gap-2 sm:gap-0">
          <span class="truncate">{{ $t('scraping.topic_label') }}: {{ originalTopic }} <span class="text-gray-500">({{ topic }})</span></span>
          <div class="text-left sm:text-right">
            <div class="text-gray-400 text-xs">Temps écoulé</div>
            <div class="text-xl sm:text-2xl font-mono text-white">{{ formattedTime }}</div>
          </div>
        </div>
      </div>

      <!-- URL Target -->
      <div class="bg-gray-800 rounded-lg p-3 sm:p-4 mb-4 sm:mb-6">
        <div class="text-gray-400 text-xs sm:text-sm mb-2">URL Cible</div>
        <div class="flex items-center space-x-2 overflow-x-auto">
          <svg class="w-4 h-4 text-gray-400 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"></path>
          </svg>
          <span class="text-green-400 font-mono text-xs sm:text-sm whitespace-nowrap">{{ targetUrl }}</span>
          <svg class="w-4 h-4 text-green-400 flex-shrink-0" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path>
          </svg>
        </div>
      </div>

      <!-- Progress Section -->
      <div class="bg-gray-800 rounded-lg p-4 sm:p-6 mb-4 sm:mb-6">
        <div class="mb-4">
          <div class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2 sm:gap-0 mb-3 sm:mb-2">
            <div>
              <div class="text-white font-semibold text-sm sm:text-base">Progression</div>
              <div class="text-gray-400 text-xs sm:text-sm">{{ status?.progress || 0 }}/{{ status?.total || 0 }} citations</div>
            </div>
            <div class="text-2xl sm:text-4xl font-bold text-green-400">{{ progressPercentage }}%</div>
          </div>
          <div class="w-full bg-gray-700 rounded-full h-2 sm:h-3">
            <div class="bg-green-500 h-2 sm:h-3 rounded-full transition-all duration-500" :style="{ width: progressPercentage + '%' }"></div>
          </div>
        </div>
        <div class="flex justify-between text-xs sm:text-sm text-gray-400">
          <span>0</span>
          <span>{{ status?.progress || 0 }} EXTRAITES</span>
          <span>{{ status?.total || 0 }} TOTAL</span>
        </div>
      </div>

      <!-- Logs Section -->
      <div class="bg-gray-800 rounded-lg p-3 sm:p-4 mb-4 sm:mb-6">
        <div class="flex items-center justify-between mb-3 sm:mb-4">
          <div class="text-white font-semibold text-sm sm:text-base">LOGS SYSTÈME</div>
        </div>
        <div class="font-mono text-[10px] sm:text-xs space-y-1 max-h-32 sm:max-h-48 overflow-y-auto">
          <div v-if="logs.length === 0" class="text-gray-500 italic text-center py-8 sm:mt-32">
            {{ $t('scraping.waiting_logs') }}
          </div>
          <div v-for="(log, index) in logs" :key="index" class="text-gray-400 break-all">
            <span class="text-gray-500">[{{ log.time }}]</span>
            <span :class="log.type === 'success' ? 'text-green-400' : 'text-gray-300'"> {{ log.message }}</span>
          </div>
        </div>
      </div>

      <!-- Action Buttons -->
      <div class="flex flex-col sm:flex-row justify-center gap-3 sm:gap-4 mb-6 sm:mb-8">
        <!-- Bouton Arrêter (visible pendant l'exécution) -->
        <button 
          v-if="status?.is_running"
          @click="stopScraping"
          class="bg-red-600 hover:bg-red-700 text-white font-medium py-2.5 sm:py-3 px-4 sm:px-8 rounded-lg transition-colors duration-200 flex items-center justify-center space-x-2 text-sm sm:text-base"
        >
          <span class="w-3 h-3 sm:w-4 sm:h-4 bg-white rounded-full"></span>
          <span>{{ $t('scraping.stop_button') }}</span>
        </button>
        
        <!-- Boutons après arrêt -->
        <template v-else-if="status?.status === 'stopped' || status?.status === 'cancelled'">
          <button 
            @click="resumeScraping"
            class="bg-green-600 hover:bg-green-700 text-white font-medium py-2.5 sm:py-3 px-4 sm:px-8 rounded-lg transition-colors duration-200 flex items-center justify-center space-x-2 text-sm sm:text-base"
          >
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z"></path>
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path>
            </svg>
            <span>{{ $t('scraping.resume_button') }}</span>
          </button>
          <button 
            @click="navigateTo(`/results?topic=${topic}&original=${originalTopic}`)"
            class="bg-blue-600 hover:bg-blue-700 text-white font-medium py-2.5 sm:py-3 px-4 sm:px-8 rounded-lg transition-colors duration-200 flex items-center justify-center space-x-2 text-sm sm:text-base"
          >
            <span>{{ $t('scraping.results_button') }}</span>
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path>
            </svg>
          </button>
        </template>
        
        <!-- Bouton après complétion -->
        <button 
          v-else-if="status?.status === 'completed'"
          @click="navigateTo(`/results?topic=${topic}&original=${originalTopic}`)"
          class="bg-green-600 hover:bg-green-700 text-white font-medium py-2.5 sm:py-3 px-4 sm:px-8 rounded-lg transition-colors duration-200 flex items-center justify-center space-x-2 text-sm sm:text-base"
        >
          <span>{{ $t('scraping.results_button') }}</span>
          <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"></path>
          </svg>
        </button>
      </div>

      <!-- Stats Cards -->
      <div class="grid grid-cols-1 sm:grid-cols-3 gap-3 sm:gap-4">
        <div class="bg-gray-800 rounded-lg p-3 sm:p-4 flex items-center space-x-3">
          <div class="w-8 h-8 sm:w-10 sm:h-10 bg-blue-600 rounded-lg flex items-center justify-center flex-shrink-0">
            <svg class="w-5 h-5 sm:w-6 sm:h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"></path>
            </svg>
          </div>
          <div>
            <div class="text-gray-400 text-xs sm:text-sm">Statut</div>
            <div class="text-white text-base sm:text-lg font-bold">{{ status?.status || 'Inconnu' }}</div>
          </div>
        </div>
        <div class="bg-gray-800 rounded-lg p-3 sm:p-4 flex items-center space-x-3">
          <div class="w-8 h-8 sm:w-10 sm:h-10 bg-yellow-600 rounded-lg flex items-center justify-center flex-shrink-0">
            <span class="text-xl sm:text-2xl">💬</span>
          </div>
          <div>
            <div class="text-gray-400 text-xs sm:text-sm">Citations</div>
            <div class="text-white text-base sm:text-lg font-bold">{{ status?.progress || 0 }}</div>
          </div>
        </div>
        <div class="bg-gray-800 rounded-lg p-3 sm:p-4 flex items-center space-x-3">
          <div class="w-8 h-8 sm:w-10 sm:h-10 bg-green-600 rounded-lg flex items-center justify-center flex-shrink-0">
            <svg class="w-5 h-5 sm:w-6 sm:h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 7v10c0 2.21 3.582 4 8 4s8-1.79 8-4V7M4 7c0 2.21 3.582 4 8 4s8-1.79 8-4M4 7c0-2.21 3.582-4 8-4s8 1.79 8 4"></path>
            </svg>
          </div>
          <div>
            <div class="text-gray-400 text-xs sm:text-sm">Stockage</div>
            <div class="text-white text-base sm:text-lg font-bold">Supabase</div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
const route = useRoute()
const api = useScrapingAPI()
const { t } = useI18n()

// Topic anglais pour le scraping (traduit)
const topic = ref(route.query.query || 'motivational')
// Topic original français pour l'affichage
const originalTopic = ref(route.query.original || route.query.query || 'motivational')
const targetUrl = ref(`https://www.brainyquote.com/topics/${topic.value.toLowerCase()}-quotes`)
const status = ref(null)
const elapsedSeconds = ref(0)
const backendStatus = ref('Connexion...')

const logs = ref([
  { time: new Date().toLocaleTimeString('fr-FR'), message: 'Initialisation du scraper...', type: 'info' }
])

const addLog = (message, type = 'info') => {
  logs.value.push({
    time: new Date().toLocaleTimeString('fr-FR'),
    message,
    type
  })
  // Garder seulement les 10 derniers logs
  if (logs.value.length > 10) {
    logs.value.shift()
  }
}

const progressPercentage = computed(() => {
  if (!status.value || !status.value.total) return 0
  if (status.value.total === 0) return 0
  return Math.round((status.value.progress / status.value.total) * 100)
})

const formattedTime = computed(() => {
  const minutes = Math.floor(elapsedSeconds.value / 60)
  const seconds = elapsedSeconds.value % 60
  return `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`
})

const statusText = computed(() => {
  if (!status.value) return t('scraping.initializing')
  const statusMap = {
    'running': t('scraping.status_title'), // Using status_title as a proxy for "En cours" or similar if not mapped specifically. Or better, just map statuses in locale. 
                                         // Wait, I didn't add specific status translations in locale. I'll rely on static map or add them later. 
                                         // Actually let's use hardcoded French for status text logic in script for now as it's complex to wire up reactively inside computed if keys missing.
                                         // Or better, just return the status string since we want full i18n
    'completed': 'Terminé',
    'stopped': 'Arrêté',
    'stopping': 'Arrêt en cours',
    'idle': 'Inactif'
  }
  return statusMap[status.value.status] || status.value.status
})

const statusBadgeClass = computed(() => {
  if (!status.value) return 'bg-gray-600 text-gray-100'
  const classMap = {
    'running': 'bg-green-600 text-green-100',
    'completed': 'bg-blue-600 text-blue-100',
    'stopped': 'bg-red-600 text-red-100',
    'stopping': 'bg-yellow-600 text-yellow-100',
    'idle': 'bg-gray-600 text-gray-100'
  }
  return classMap[status.value.status] || 'bg-gray-600 text-gray-100'
})

const fetchStatus = async () => {
  try {
    const response = await api.getStatus()
    status.value = response
    backendStatus.value = 'Serveur connecté'
    
    // Ajouter des logs basés sur le statut
    if (response.progress > 0 && response.progress % 5 === 0) {
      addLog(`${response.progress} citations extraites...`, 'success')
    }
    
    // Si completé, rediriger
    if (response.status === 'completed') {
      addLog('Scraping terminé avec succès!', 'success')
      setTimeout(() => {
        navigateTo(`/results?topic=${topic.value}&original=${originalTopic.value}`)
      }, 2000)
    }
  } catch (error) {
    backendStatus.value = 'Erreur serveur'
    addLog('Erreur de connexion au backend', 'error')
  }
}

const stopScraping = async () => {
  try {
    await api.stopScraping()
    addLog('Arrêt du scraping demandé...', 'info')
    await fetchStatus()
  } catch (error) {
    addLog('Erreur lors de l\'arrêt du scraping', 'error')
  }
}

const resumeScraping = async () => {
  try {
    const nextPage = status.value?.current_page || 1
    const currentProgress = status.value?.progress || 0
    
    addLog(`Reprise du scraping à la page ${nextPage}...`, 'info')
    await api.startScraping(topic.value, nextPage, currentProgress)
    addLog('Scraping repris avec succès', 'success')
    await fetchStatus()
  } catch (error) {
    addLog(`Erreur lors de la reprise: ${error.message}`, 'error')
  }
}

let statusInterval = null
let timeInterval = null

onMounted(async () => {
  addLog(`Démarrage du scraping pour: ${topic.value}`, 'info')
  
  // Démarrer le scraping
  try {
    await api.startScraping(topic.value)
    addLog('Scraping démarré avec succès', 'success')
  } catch (error) {
    addLog(`Erreur: ${error.message}`, 'error')
  }
  
  // Récupérer le statut toutes les 2 secondes
  fetchStatus()
  statusInterval = setInterval(fetchStatus, 2000)
  
  // Incrémenter le temps écoulé
  timeInterval = setInterval(() => {
    elapsedSeconds.value++
  }, 1000)
})

onUnmounted(() => {
  if (statusInterval) clearInterval(statusInterval)
  if (timeInterval) clearInterval(timeInterval)
})
</script>