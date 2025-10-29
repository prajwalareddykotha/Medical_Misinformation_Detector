pip install --upgrade pip
pip install numpy scikit-learn flask sentence-transformers joblib



## 🧪 **MORE TEST CLAIMS - MISINFORMATION:**

26. "5G towers weaken your immune system and make you susceptible to viruses"
27. "Chemtrails from airplanes are spraying chemicals to control population"
28. "All cancers can be cured with high-dose vitamin B17 therapy"
29. "Modern medicine intentionally keeps people sick for profit"
30. "You can detox heavy metals from vaccines with clay baths"
31. "Autism is caused by emotional trauma during pregnancy"
32. "Diabetes can be completely reversed in 30 days with this one herb"
33. "The COVID-19 pandemic was planned to implement global surveillance"
34. "All mental health medications cause permanent brain damage"
35. "Organ donation leads to spiritual energy loss and health problems"

36. "Eating only raw foods can cure all digestive disorders"
37. "Medical doctors receive commissions for prescribing certain drugs"
38. "Childhood vaccines contain aborted fetal tissue"
39. "Sunscreen causes cancer and blocks essential vitamin D absorption"
40. "All chronic pain can be eliminated with proper mindset alone"

## ✅ **MORE TEST CLAIMS - FACTUAL:**

41. "Regular dental checkups help prevent gum disease and tooth decay"
42. "Physical therapy can improve mobility after joint injuries"
43. "Vaccines undergo rigorous safety testing before public use"
44. "Balanced nutrition supports healthy child development"
45. "Stress management techniques can lower blood pressure"

46. "Antibiotics are ineffective against viral infections like colds"
47. "Proper hydration is essential for kidney function"
48. "Exercise releases endorphins that improve mood"
49. "Sleep apnea treatment reduces cardiovascular risk factors"
50. "Medical research follows ethical guidelines and peer review"

51. "Prenatal care improves birth outcomes for mother and baby"
52. "Cancer screening can detect diseases at earlier, more treatable stages"
53. "Handwashing reduces gastrointestinal illness transmission"
54. "Blood pressure monitoring helps manage hypertension"
55. "Immunotherapy represents an advance in cancer treatment"

## 🎯 **MORE BORDERLINE/AMBIGUOUS:**

56. "Some alternative therapies show promise but require more research"
57. "Individual genetic variations affect drug metabolism rates"
58. "The placebo effect demonstrates mind-body connections in healing"
59. "Nutritional science continues to evolve with new discoveries"
60. "Environmental factors contribute to autoimmune disease prevalence"

61. "Medical imaging technology has improved diagnostic accuracy"
62. "Patient lifestyle choices influence treatment outcomes"
63. "Healthcare disparities exist across different socioeconomic groups"
64. "Preventive medicine focuses on wellness rather than disease treatment"
65. "Medical guidelines are updated as new evidence emerges"

## 🌟 **REAL-WORLD RECENT CLAIMS:**

66. "Weight loss drugs like Ozempic cause stomach paralysis"
67. "Artificial sweeteners alter gut bacteria and increase diabetes risk"
68. "Long COVID symptoms can persist for months after infection"
69. "Social media use correlates with rising teen mental health issues"
70. "Climate change is expanding the range of mosquito-borne diseases"

**These cover various medical topics and difficulty levels to thoroughly test your model's real-world performance!** 🔬








1. Sentence Transformer Model:
all-MiniLM-L6-v2

Purpose: Converts text into numerical embeddings (384-dimensional vectors)

What it does: Understands the semantic meaning of medical claims

Input: Raw text → Output: Numerical vectors

2. Random Forest Classifier:
RandomForestClassifier from scikit-learn

Purpose: Makes the actual prediction (factual vs misinformation)

What it does: Takes sentence embeddings and classifies them

Input: 384-dimensional vectors → Output: 0 (Factual) or 1 (Misinformation)






"We created our own medical dataset because:

Real medical misinformation data is hard to get - limited and legal issues

We made 3,000 synthetic examples that act like real medical claims

Mixed factual + misinformation with realistic patterns

84% accuracy - works well on new, unseen medical claims

Includes verification links to WHO, CDC, PubMed for each prediction"