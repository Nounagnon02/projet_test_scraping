// Dictionnaire de traduction des sujets français → anglais
const topicTranslations: Record<string, string> = {
    // Sujets populaires
    'succès': 'success',
    'succes': 'success',
    'vie': 'life',
    'amour': 'love',
    'motivation': 'motivation',
    'bonheur': 'happiness',
    'sagesse': 'wisdom',
    'travail': 'work',
    'argent': 'money',
    'famille': 'family',
    'amitié': 'friendship',
    'amitie': 'friendship',
    'temps': 'time',
    'espoir': 'hope',
    'rêve': 'dream',
    'reve': 'dream',
    'rêves': 'dreams',
    'reves': 'dreams',
    'courage': 'courage',
    'force': 'strength',
    'paix': 'peace',
    'liberté': 'freedom',
    'liberte': 'freedom',
    'éducation': 'education',
    'education': 'education',
    'science': 'science',
    'art': 'art',
    'musique': 'music',
    'nature': 'nature',
    'santé': 'health',
    'sante': 'health',
    'sport': 'sports',
    'voyage': 'travel',
    'aventure': 'adventure',
    'créativité': 'creativity',
    'creativite': 'creativity',
    'leadership': 'leadership',
    'innovation': 'innovation',
    'technologie': 'technology',
    'avenir': 'future',
    'passé': 'past',
    'passe': 'past',
    'présent': 'present',
    'present': 'present',
    'changement': 'change',
    'réussite': 'success',
    'reussite': 'success',
    'échec': 'failure',
    'echec': 'failure',
    'persévérance': 'perseverance',
    'perseverance': 'perseverance',
    'patience': 'patience',
    'confiance': 'confidence',
    'foi': 'faith',
    'religion': 'religion',
    'dieu': 'god',
    'philosophie': 'philosophy',
    'politique': 'politics',
    'histoire': 'history',
    'humour': 'humor',
    'attitude': 'attitude',
    'beauté': 'beauty',
    'beaute': 'beauty',
    'intelligence': 'intelligence',
    'connaissance': 'knowledge',
    'apprentissage': 'learning',
    'erreur': 'mistakes',
    'erreurs': 'mistakes',
    'objectifs': 'goals',
    'objectif': 'goals',
    'inspiration': 'inspirational',
    'positif': 'positive',
    'positives': 'positive',
    'femmes': 'women',
    'hommes': 'men',
    'enfants': 'children',
    'jeunesse': 'youth',
    'vieillesse': 'age',
    'mort': 'death',
    'naissance': 'birth'
}

export const useTranslation = () => {

    // Traduire un sujet français en anglais
    const translateTopicToEnglish = (frenchTopic: string): string => {
        const normalizedTopic = frenchTopic.toLowerCase().trim()

        // Chercher dans le dictionnaire
        if (topicTranslations[normalizedTopic]) {
            return topicTranslations[normalizedTopic]
        }

        // Si pas trouvé, retourner le sujet original (peut-être déjà en anglais)
        return normalizedTopic
    }

    // Traduire un texte anglais en français via MyMemory API (gratuit)
    const translateToFrench = async (englishText: string): Promise<string> => {
        try {
            const response = await fetch(
                `https://api.mymemory.translated.net/get?q=${encodeURIComponent(englishText)}&langpair=en|fr`
            )
            const data = await response.json()

            if (data.responseStatus === 200 && data.responseData?.translatedText) {
                return data.responseData.translatedText
            }

            // Si échec, retourner le texte original
            return englishText
        } catch (error) {
            console.error('Erreur de traduction:', error)
            return englishText
        }
    }

    // Traduire plusieurs citations en batch (avec limite pour éviter les abus)
    const translateQuotesToFrench = async (quotes: any[]): Promise<any[]> => {
        const translatedQuotes = []

        for (const quote of quotes) {
            try {
                // Traduction du texte de la citation
                const translatedText = await translateToFrench(quote.text)

                translatedQuotes.push({
                    ...quote,
                    text: translatedText,
                    originalText: quote.text // Garder l'original
                })

                // Petit délai pour éviter de surcharger l'API
                await new Promise(resolve => setTimeout(resolve, 300))
            } catch (error) {
                // En cas d'erreur, garder la citation originale
                translatedQuotes.push({
                    ...quote,
                    originalText: quote.text
                })
            }
        }

        return translatedQuotes
    }

    return {
        translateTopicToEnglish,
        translateToFrench,
        translateQuotesToFrench,
        topicTranslations
    }
}
