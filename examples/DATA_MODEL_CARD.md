# Data and Model Card: Museum Object Classifier

This is a finished example for the sample project in this tutorial.

## Summary

This small program reads a short description of a museum object and suggests a category: ceramics, textiles or metalwork. It was made to practice publishing an AI project. It is not meant for real collections.

## Data

- **What it contains:** 24 short descriptions in English, eight for each category.
- **Where it came from:** the descriptions were invented for this tutorial. They do not describe real objects or come from a real collection.
- **Permission:** MIT License. No people are described, so no consent was needed.
- **What was changed:** nothing. The category labels were written along with the descriptions.
- **What is missing:** most kinds of museum object, such as paintings, photographs, books, and objects made of wood or stone. Every description is short and in English.

## Model

- **Name and version:** `classify.py`, version 1.0.
- **How it works:** it counts which words appear in each category, then picks the category whose words best match a new description. This method is called naive Bayes.
- **Training:** it learns only from the 24 descriptions, each time it runs. It does not use an outside AI service.

## Intended use

- **Suitable for:** learning, teaching, and practicing documentation.
- **Not suitable for:** cataloging real objects, or any decision about what an object is, who made it or who it belongs to.

## Testing and results

- **How it was tested:** each description was left out in turn. The program learned from the other 23, then guessed the one it had not seen.
- **Results:** 21 of 24 correct. Textiles: 8 of 8. Ceramics: 7 of 8. Metalwork: 6 of 8.
- **Common mistakes:** it confuses objects that share words. For example, it called a cast iron pot ceramics, because the words “pot” and “rim” appear in its ceramics descriptions.

With only 24 descriptions, these results say little about how it would do on real ones.

## Risks and limits

- **Bias:** the descriptions reflect one writer’s choice of words. Someone who describes objects differently would get worse results.
- **Privacy:** the data does not describe any people.
- **Misuse:** the program always picks one of its three categories, even for a painting or a chair. It does not say when it is unsure.

## Contact and date

To report a problem, open an issue in the tutorial’s repository. Last updated December 2026.
