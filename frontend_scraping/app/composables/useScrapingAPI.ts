export const useScrapingAPI = () => {
  const config = useRuntimeConfig()
  const baseURL = config.public.apiUrl || 'https://projet-test-scraping-2.onrender.com/api/scraper'

  const startScraping = async (topic: string, startPage: number = 1, resumeProgress: number = 0) => {
    try {
      const response = await $fetch(`${baseURL}/start`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: {
          topic,
          start_page: startPage,
          resume_progress: resumeProgress
        }
      })
      return response
    } catch (error) {
      console.error('Erreur lors du démarrage du scraping:', error)
      throw error
    }
  }

  const stopScraping = async () => {
    try {
      const response = await $fetch(`${baseURL}/stop`, {
        method: 'POST'
      })
      return response
    } catch (error) {
      console.error('Erreur lors de l\'arrêt du scraping:', error)
      throw error
    }
  }

  const getStatus = async () => {
    try {
      const response = await $fetch(`${baseURL}/status`)
      return response
    } catch (error) {
      console.error('Erreur lors de la récupération du statut:', error)
      throw error
    }
  }

  const downloadData = async (topic: string, format: 'csv' | 'json') => {
    try {
      const response = await $fetch(`${baseURL}/download/${topic}/${format}`)
      return response
    } catch (error) {
      console.error('Erreur lors du téléchargement des données:', error)
      throw error
    }
  }

  return {
    startScraping,
    stopScraping,
    getStatus,
    downloadData
  }
}