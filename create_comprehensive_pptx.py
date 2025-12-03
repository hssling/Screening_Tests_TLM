#!/usr/bin/env python3
"""
Comprehensive Integrated PPTX Generator for Screening Tests
Includes all concepts, methods, applications, examples, and interactive elements

Requirements: pip install python-pptx requests
Run: python create_comprehensive_pptx.py
"""

import os
from datetime import datetime
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def fetch_screening_data():
    """Fetch comprehensive screening program data"""
    return {
        'cancer_screening_coverage': 75,
        'immunization_coverage': 76,
        'anc_registration': 79,
        'institutional_deliveries': 89,
        'diabetes_prevalence': 10,
        'hiv_prevalence_high_risk': 1,
        'breast_cancer_prevalence': 0.5,
        'pe_prevalence_ed': 20,
        'last_updated': datetime.now().strftime('%Y-%m-%d')
    }

def create_comprehensive_screening_pptx():
    prs = Presentation()

    # Fetch comprehensive data
    data = fetch_screening_data()

    # Slide 1: Title Slide
    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = title_slide.shapes.title
    subtitle = title_slide.placeholders[1]

    title.text = "Comprehensive Guide to Screening Tests"
    subtitle.text = "Concepts, Methods, Applications & Clinical Decision Making\nDr. Siddalingaiah H. S.\nDecember 2025"

    # Slide 2: Agenda
    agenda_slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = agenda_slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Comprehensive Agenda'
    tf = body_shape.text_frame
    tf.text = '• Screening Fundamentals & Definitions\n• Wilson & Jungner Criteria\n• Test Performance Metrics\n• ROC Curves & Advanced Concepts\n• Screening Methods & Technologies\n• Disease-Specific Applications\n• Clinical Decision Making\n• Indian Context & Challenges\n• Future Directions & Integration'

    # Slide 3: What is Screening?
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Screening Fundamentals'
    tf = body_shape.text_frame
    tf.text = 'SCREENING is the systematic application of a test to identify individuals at risk of a specific disorder who require further investigation or treatment.\n\nKEY CHARACTERISTICS:\n• Applied to apparently healthy populations\n• Early detection of diseases/conditions\n• Followed by diagnostic confirmation\n• Public health intervention tool\n• Cost-effective preventive strategy'

    # Slide 4: Screening vs Diagnosis
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Screening vs Diagnosis: Clear Distinction'
    tf = body_shape.text_frame
    tf.text = 'SCREENING:\n✓ Applied to asymptomatic individuals\n✓ High sensitivity preferred\n✓ Population-based approach\n✓ May have false positives\n✓ Lead time to treatment\n\nDIAGNOSIS:\n✓ Applied to symptomatic individuals\n✓ High specificity preferred\n✓ Individual-based approach\n✓ Confirmatory testing\n✓ Immediate treatment decision'

    # Slide 5: Wilson & Jungner Criteria - Part 1
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Wilson & Jungner Criteria (1-5)'
    tf = body_shape.text_frame
    tf.text = 'THE CONDITION:\n1. 🔴 Important public health problem\n2. 🔴 Natural history well understood\n3. 🔴 Detectable preclinical phase exists\n4. 🔴 Effective treatment available\n5. 🔴 Suitable screening test exists\n\nTHE TEST:\n6. 🟡 Acceptable to target population\n7. 🟡 Repeatable testing possible'

    # Slide 6: Wilson & Jungner Criteria - Part 2
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Wilson & Jungner Criteria (8-10)'
    tf = body_shape.text_frame
    tf.text = 'THE PROGRAM:\n8. 🟢 Agreed policy on treatment of cases\n9. 🟢 Cost-effective compared to other interventions\n10. 🟡 Continuous process with quality assurance\n\nMODERN ADDITIONS:\n• Evidence from randomized trials\n• Cost-benefit analysis\n• Equity considerations\n• Minimal harm from screening'

    # Slide 7: Test Performance Metrics - Basic
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Test Performance: Basic Metrics'
    tf = body_shape.text_frame
    tf.text = 'SENSITIVITY (True Positive Rate)\nSensitivity = TP / (TP + FN) × 100%\n• Ability to correctly identify diseased individuals\n• Higher sensitivity = fewer false negatives\n• Preferred for serious diseases\n\nSPECIFICITY (True Negative Rate)\nSpecificity = TN / (TN + FP) × 100%\n• Ability to correctly identify healthy individuals\n• Higher specificity = fewer false positives\n• Preferred for confirmatory testing'

    # Slide 8: Predictive Values
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Predictive Values: Clinical Utility'
    tf = body_shape.text_frame
    tf.text = 'POSITIVE PREDICTIVE VALUE (PPV)\nPPV = TP / (TP + FP) × 100%\n• Probability that positive test = true disease\n• Depends on prevalence and specificity\n• Higher in high-prevalence populations\n\nNEGATIVE PREDICTIVE VALUE (NPV)\nNPV = TN / (TN + FN) × 100%\n• Probability that negative test = true absence\n• Depends on prevalence and sensitivity\n• Higher in low-prevalence populations'

    # Slide 9: Likelihood Ratios
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Likelihood Ratios: Quantitative Strength'
    tf = body_shape.text_frame
    tf.text = 'POSITIVE LIKELIHOOD RATIO (LR+)\nLR+ = Sensitivity / (1 - Specificity)\n• How much more likely positive test in diseased\n• LR+ > 10: Strong evidence for disease\n• LR+ 5-10: Moderate evidence for disease\n\nNEGATIVE LIKELIHOOD RATIO (LR-)\nLR- = (1 - Sensitivity) / Specificity\n• How much less likely negative test in diseased\n• LR- < 0.1: Strong evidence against disease\n• LR- 0.1-0.2: Moderate evidence against disease'

    # Slide 10: ROC Curves Explained
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'ROC Curves: Test Discrimination'
    tf = body_shape.text_frame
    tf.text = 'Receiver Operating Characteristic Curves\n• Plot sensitivity vs (1 - specificity)\n• Show performance at different cut-offs\n• Diagonal line = no discrimination (AUC=0.5)\n\nAREA UNDER CURVE (AUC) INTERPRETATION:\n• 0.9 - 1.0: Excellent discrimination\n• 0.8 - 0.9: Good discrimination\n• 0.7 - 0.8: Fair discrimination\n• 0.6 - 0.7: Poor discrimination\n• 0.5 - 0.6: Very poor discrimination'

    # Slide 11: Prevalence Effect on PPV
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Prevalence Effect: Same Test, Different Populations'
    tf = body_shape.text_frame
    tf.text = 'EXAMPLE: HIV Rapid Test (Sensitivity 99%, Specificity 98%)\n\nHigh-Risk Population (Prevalence 1%):\nPPV = (0.99 × 0.01) / (0.99 × 0.01 + 0.02 × 0.99) = 40%\n\nGeneral Population (Prevalence 0.1%):\nPPV = (0.99 × 0.001) / (0.99 × 0.001 + 0.02 × 0.999) = 4.7%\n\nKEY LESSON: Test performance depends on population characteristics!'

    # Slide 12: Screening Methods - Clinical
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Screening Methods: Clinical Approaches'
    tf = body_shape.text_frame
    tf.text = 'PHYSICAL EXAMINATION:\n• Blood pressure measurement\n• Body mass index (BMI) calculation\n• Visual inspection (VIA for cervical cancer)\n• Breast self-examination\n\nQUESTIONNAIRES & INTERVIEWS:\n• Health risk assessment\n• Family history evaluation\n• Lifestyle factor assessment\n• Symptom checklists'

    # Slide 13: Screening Methods - Laboratory
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Screening Methods: Laboratory Tests'
    tf = body_shape.text_frame
    tf.text = 'BLOOD TESTS:\n• Glucose (diabetes screening)\n• Lipid profile (cardiovascular risk)\n• PSA (prostate cancer)\n• Tumor markers (CA-125, CEA)\n\nURINE TESTS:\n• Proteinuria (kidney disease)\n• Hematuria (bladder cancer)\n• Glucose (diabetes)\n\nOTHER:\n• Stool occult blood (colorectal cancer)\n• Sputum cytology (lung cancer)'

    # Slide 14: Screening Methods - Imaging
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Screening Methods: Imaging Technologies'
    tf = body_shape.text_frame
    tf.text = 'MAMMOGRAPHY:\n• Breast cancer screening\n• Age 40-74 years\n• Annual/biennial screening\n• Digital vs film mammography\n\nCHEST X-RAY:\n• Tuberculosis screening\n• Occupational health\n• Mass screening programs\n\nULTRASOUND:\n• Abdominal aortic aneurysm\n• Thyroid nodules\n• Carotid artery stenosis'

    # Slide 15: Cancer Screening Programs
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Cancer Screening: Evidence-Based Programs'
    tf = body_shape.text_frame
    tf.text = 'BREAST CANCER:\n• Mammography: Age 40-74, annual/biennial\n• Clinical breast exam: Annual\n• Self-breast exam: Monthly\n\nCERVICAL CANCER:\n• Pap smear: Age 21-65, 3-yearly\n• HPV testing: Age 30-65, 5-yearly\n• VIA: Low-resource settings\n\nCOLORECTAL CANCER:\n• Colonoscopy: Age 45-75, 10-yearly\n• FIT: Annual\n• FOBT: Annual'

    # Slide 16: Cardiovascular Risk Screening
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Cardiovascular Risk Screening'
    tf = body_shape.text_frame
    tf.text = 'BLOOD PRESSURE:\n• ≥140/90 mmHg = Hypertension\n• Annual screening recommended\n• Ambulatory monitoring for confirmation\n\nLIPIDS:\n• Total cholesterol ≥200 mg/dL\n• LDL ≥130 mg/dL\n• HDL <40 mg/dL (men), <50 mg/dL (women)\n\nDIABETES:\n• Fasting glucose ≥126 mg/dL\n• HbA1c ≥6.5%\n• Oral glucose tolerance test'

    # Slide 17: Practical Example 1 - Diabetes
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = f'Example 1: Diabetes Screening (Prevalence {data["diabetes_prevalence"]}%)'
    tf = body_shape.text_frame
    tf.text = f'Fasting Glucose Test Performance:\n• Sensitivity: 85%\n• Specificity: 90%\n\nCALCULATIONS:\nPPV = (0.85 × {data["diabetes_prevalence"]/100}) / (0.85 × {data["diabetes_prevalence"]/100} + 0.10 × {1-data["diabetes_prevalence"]/100}) × 100% = 57%\n\nNPV = (0.90 × {100-data["diabetes_prevalence"]}) / (0.90 × {100-data["diabetes_prevalence"]} + 0.15 × {data["diabetes_prevalence"]}) × 100% = 98%\n\nCLINICAL INTERPRETATION:\n• Good rule-out test (high NPV)\n• Moderate rule-in test (PPV depends on population)'

    # Slide 18: Practical Example 2 - HIV
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = f'Example 2: HIV Rapid Test (High-Risk Population {data["hiv_prevalence_high_risk"]}%)'
    tf = body_shape.text_frame
    tf.text = f'Rapid Antibody Test Performance:\n• Sensitivity: 99.5%\n• Specificity: 98.5%\n\nCALCULATIONS:\nPPV = (0.995 × {data["hiv_prevalence_high_risk"]/100}) / (0.995 × {data["hiv_prevalence_high_risk"]/100} + 0.015 × {1-data["hiv_prevalence_high_risk"]/100}) × 100% = 40%\n\nNPV = (0.985 × {100-data["hiv_prevalence_high_risk"]}) / (0.985 × {100-data["hiv_prevalence_high_risk"]} + 0.005 × {data["hiv_prevalence_high_risk"]}) × 100% = 99.9%\n\nCLINICAL INTERPRETATION:\n• Excellent rule-out test\n• Moderate rule-in test in high-risk populations'

    # Slide 19: Practical Example 3 - Mammography
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = f'Example 3: Mammography (Age 50-59, Prevalence {data["breast_cancer_prevalence"]}%)'
    tf = body_shape.text_frame
    tf.text = f'Digital Mammography Performance:\n• Sensitivity: 85%\n• Specificity: 90%\n\nCALCULATIONS:\nPPV = (0.85 × {data["breast_cancer_prevalence"]/100}) / (0.85 × {data["breast_cancer_prevalence"]/100} + 0.10 × {1-data["breast_cancer_prevalence"]/100}) × 100% = 9.5%\n\nNPV = (0.90 × {100-data["breast_cancer_prevalence"]}) / (0.90 × {100-data["breast_cancer_prevalence"]} + 0.15 × {data["breast_cancer_prevalence"]}) × 100% = 99.8%\n\nCLINICAL INTERPRETATION:\n• High false positive rate\n• Excellent rule-out test\n• Requires careful patient counseling'

    # Slide 20: Decision Making Framework
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Clinical Decision Making: When to Screen?'
    tf = body_shape.text_frame
    tf.text = 'CRITERIA FOR SCREENING PROGRAMS:\n\n1. 📊 Important Health Problem\n   • Significant morbidity/mortality burden\n   • Public health priority\n\n2. 🔬 Test Characteristics\n   • Acceptable sensitivity/specificity\n   • Safe, affordable, acceptable\n\n3. 💊 Effective Treatment\n   • Proven treatment for detected cases\n   • Better outcomes with early intervention\n\n4. 💰 Cost-Effectiveness\n   • Benefits outweigh costs\n   • Resource allocation considerations'

    # Slide 21: Choosing Between Tests
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Choosing Tests: Clinical Context Matters'
    tf = body_shape.text_frame
    tf.text = 'FOR SERIOUS DISEASES:\n• Prioritize HIGH SENSITIVITY\n• Minimize false negatives\n• Accept some false positives\n• Example: Cancer screening\n\nFOR TREATABLE CONDITIONS:\n• Balance sensitivity & specificity\n• Consider cost implications\n• Example: Hypertension screening\n\nFOR LIMITED RESOURCES:\n• Simple, acceptable tests\n• High positive predictive value\n• Example: Low-resource settings'

    # Slide 22: Overdiagnosis & Overtreatment
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Overdiagnosis & Overtreatment: Hidden Harms'
    tf = body_shape.text_frame
    tf.text = 'OVERDIAGNOSIS:\n• Detection of indolent lesions\n• "Cancer" that never progresses\n• Leads to unnecessary anxiety/treatment\n\nOVERTREATMENT:\n• Treatment of non-progressive disease\n• Unnecessary surgery/radiation/chemotherapy\n• Long-term side effects\n\nLENGTH BIAS:\n• Slow-growing tumors more likely detected\n• Appear to have better prognosis\n• Inflates screening benefits'

    # Slide 23: Indian Context - Current Status
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Screening in India: Current Status'
    tf = body_shape.text_frame
    tf.text = f'COVERAGE STATISTICS:\n• Immunization: {data["immunization_coverage"]}%\n• ANC Registration: {data["anc_registration"]}%\n• Institutional Deliveries: {data["institutional_deliveries"]}%\n• Cancer Screening: Limited (<10%)\n\nNATIONAL PROGRAMS:\n• Rashtriya Swasthya Bima Yojana\n• NPCDCS (Cancer, Diabetes, CVD)\n• Rashtriya Bal Swasthya Karyakram\n• National Cancer Control Programme\n\nCHALLENGES:\n• Rural-urban disparities\n• Limited infrastructure\n• Health literacy gaps'

    # Slide 24: Challenges in India
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Implementation Challenges in India'
    tf = body_shape.text_frame
    tf.text = 'INFRASTRUCTURE LIMITATIONS:\n• Shortage of healthcare workers\n• Limited laboratory facilities\n• Poor supply chain management\n• Geographic barriers\n\nSOCIOCULTURAL FACTORS:\n• Low health literacy\n• Stigma associated with diseases\n• Gender disparities in access\n• Traditional healing preferences\n\nFINANCIAL CONSTRAINTS:\n• Out-of-pocket expenditures\n• Limited health insurance coverage\n• Competing health priorities\n• Cost-effectiveness concerns'

    # Slide 25: Future Directions
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Future of Screening: Innovation & Integration'
    tf = body_shape.text_frame
    tf.text = 'DIGITAL HEALTH INTEGRATION:\n• Mobile health applications\n• Telemedicine screening\n• Electronic health records\n• AI-assisted interpretation\n\nPOINT-OF-CARE TESTING:\n• Rapid diagnostic tests\n• Wearable monitoring devices\n• Home-based screening kits\n• Community health worker support\n\nPERSONALIZED SCREENING:\n• Risk-based algorithms\n• Genetic risk stratification\n• Lifestyle factor integration\n• Machine learning predictions'

    # Slide 26: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Conclusion: Evidence-Based Screening'
    tf = body_shape.text_frame
    tf.text = 'KEY TAKEAWAYS:\n\n• Screening is a powerful preventive tool when properly implemented\n• Test performance depends on population and clinical context\n• Wilson & Jungner criteria provide essential framework\n• Balance benefits vs harms (overdiagnosis, overtreatment)\n• India needs strengthened screening infrastructure\n• Integration with primary healthcare essential\n• Continuous evaluation and quality improvement required\n\n"Screening should do more good than harm"\n\nData updated: {data["last_updated"]}\nThank you!'

    # Save the presentation
    prs.save('Comprehensive_Screening_Guide.pptx')
    print("Comprehensive screening PPTX presentation created successfully!")

if __name__ == "__main__":
    create_comprehensive_screening_pptx()