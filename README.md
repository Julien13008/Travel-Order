# 🚉 Voice2Route – Trouver le plus court chemin entre deux gares grâce à la voix

## 🎯 Description du projet

**Voice2Route** est une application d’intelligence artificielle qui permet à un utilisateur de **parler naturellement** pour demander un itinéraire entre deux gares.  
L’application convertit la voix en texte, identifie les gares mentionnées, puis calcule **le chemin le plus court** entre elles à l’aide des algorithmes **Dijkstra** et **A\***.

Exemple d’utilisation :
> 🎤 « Quel est le chemin le plus rapide entre Gare de Lyon et Marseille ? »

➡️ L’application renvoie le trajet optimal avec les étapes et la distance totale.

---

## 🧠 Objectifs pédagogiques

Ce projet a été réalisé dans le cadre d’un projet d’école afin de :

- Combiner **Speech-to-Text (voix → texte)** et **analyse de graphes**  
- Implémenter et comparer **les algorithmes de plus court chemin (Dijkstra, A\*)**  
- Traiter des **données réelles** issues du réseau ferroviaire français  
- Concevoir une **pipeline IA complète** : voix → texte → compréhension → calcul → affichage  

---

## ⚙️ Stack technique

| Domaine | Technologies utilisées |
|----------|------------------------|
| **Speech-to-Text** | `Whisper` (OpenAI) ou `SpeechRecognition` |
| **Analyse du texte (NLP)** | `spaCy` ou `Transformers` |
| **Algorithmes de graphes** | `NetworkX`, `OSMnx` |
| **Données** | Fichier CSV (`stops.txt` ou `gares.csv`) |
| **Langage principal** | Python 3 |

---

## 🗺️ Fonctionnement

1. 🎙️ **Entrée vocale**  
   L’utilisateur enregistre sa demande via le micro.

2. 📝 **Transcription vocale**  
   Le module Speech-to-Text convertit la voix en texte.

3. 🧩 **Extraction des gares**  
   Le texte est analysé pour détecter les noms des gares (via NLP).

4. 🧮 **Calcul du plus court chemin**  
   Le graphe ferroviaire est construit à partir du CSV contenant les gares et leurs connexions.  
   Les algorithmes **Dijkstra** et **A\*** sont utilisés pour trouver le trajet optimal.

5. 🗺️ **Affichage du résultat**  
   Le chemin est visualisé sur une carte interactive (OSMnx / matplotlib).
