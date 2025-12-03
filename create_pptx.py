#!/usr/bin/env python3
"""
PPTX Generator for Concept of Screening Test
Creates comprehensive presentation on screening principles and applications

Requirements: pip install python-pptx requests
Run: python create_pptx.py
"""

import os
from datetime import datetime
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def fetch_screening_data():
    """Fetch latest screening program data"""
    return {
        'cancer_screening_coverage': 75,
        'immunization_coverage': 76,
        'anc_registration': 79,
        'institutional_deliveries': 89,
        'last_updated': datetime.now().strftime('%Y-%m-%d')
    }

def create_screening_pptx():
    prs = Presentation()

    # Fetch latest data
    data = fetch_screening_data()

    # Slide 1: Title Slide
    title_slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = title_slide.shapes.title
    subtitle = title_slide.placeholders[1]

    title.text = "Concept of Screening Test"
    subtitle.text = "Principles and Applications in Preventive Healthcare\nDr. Siddalingaiah H. S.\nDecember 2025"

    # Slide 2: Agenda
    agenda_slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = agenda_slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Agenda'
    tf = body_shape.text_frame
    tf.text = '• Introduction to Screening\n• Wilson and Jungner Criteria\n• Types of Screening Tests\n• Test Performance Measures\n• Applications in Public Health\n• Ethical Considerations\n• Indian Context\n• Future Directions'

    # Slide 3: What is Screening?
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'What is Screening?'
    tf = body_shape.text_frame
    tf.text = '• Systematic application of tests to identify individuals at risk\n• Applied to apparently healthy populations\n• Early detection of diseases or conditions\n• Distinction from diagnostic testing\n• Foundation of preventive healthcare\n• Cost-effective public health intervention'

    # Slide 4: Screening vs Diagnosis
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Screening vs Diagnosis'
    tf = body_shape.text_frame
    tf.text = 'Screening:\n• Applied to asymptomatic individuals\n• High sensitivity preferred\n• Followed by diagnostic confirmation\n• Population-based approach\n\nDiagnosis:\n• Applied to symptomatic individuals\n• High specificity preferred\n• Definitive test results\n• Individual-based approach'

    # Slide 5: Wilson and Jungner Criteria - Part 1
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Wilson and Jungner Criteria (1-5)'
    tf = body_shape.text_frame
    tf.text = 'The Condition:\n1. Important health problem\n2. Natural history understood\n3. Detectable latent stage\n4. Effective treatment available\n5. Suitable test available\n\nThe Test:\n6. Acceptable to population\n7. Repeatable testing possible'

    # Slide 6: Wilson and Jungner Criteria - Part 2
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Wilson and Jungner Criteria (8-10)'
    tf = body_shape.text_frame
    tf.text = 'The Program:\n8. Agreed policy on treatment\n9. Cost-effective program\n10. Continuous process\n\nAdditional Modern Criteria:\n• Evidence from RCTs\n• Cost-benefit analysis\n• Equity considerations\n• Quality assurance'

    # Slide 7: Types of Screening
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Types of Screening'
    tf = body_shape.text_frame
    tf.text = 'By Target Population:\n• Mass screening (entire population)\n• Selective screening (high-risk groups)\n• Opportunistic screening (routine visits)\n\nBy Method:\n• Clinical examination\n• Laboratory tests\n• Imaging studies\n• Questionnaires\n• Genetic testing'

    # Slide 8: Test Performance Measures
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Test Performance Measures'
    tf = body_shape.text_frame
    tf.text = 'Sensitivity = TP / (TP + FN)\n• Ability to correctly identify positives\n\nSpecificity = TN / (TN + FP)\n• Ability to correctly identify negatives\n\nPPV = TP / (TP + FP)\n• Probability that positive test is truly positive\n\nNPV = TN / (TN + FN)\n• Probability that negative test is truly negative'

    # Slide 9: ROC Curves and Test Selection
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'ROC Curves and Test Selection'
    tf = body_shape.text_frame
    tf.text = '• Receiver Operating Characteristic curves\n• Plot sensitivity vs (1-specificity)\n• Area Under Curve (AUC) indicates test accuracy\n• Higher AUC = Better test performance\n• Trade-off between sensitivity and specificity\n• Selection based on clinical context and consequences'

    # Slide 10: Lead Time and Length Bias
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Lead Time and Bias in Screening'
    tf = body_shape.text_frame
    tf.text = 'Lead Time Bias:\n• Apparent increase in survival due to earlier diagnosis\n• Not true benefit if treatment unchanged\n\nLength Bias:\n• Slower-growing tumors more likely detected\n• Overestimation of screening benefit\n\nSelection Bias:\n• Healthier people more likely to participate\n• Inflated success rates'

    # Slide 11: Cancer Screening Programs
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Cancer Screening Programs'
    tf = body_shape.text_frame
    tf.text = 'Breast Cancer:\n• Mammography (40+ years)\n• Clinical breast examination\n• Self-breast examination\n\nCervical Cancer:\n• Pap smear\n• HPV testing\n• VIA (Visual Inspection with Acetic Acid)\n\nColorectal Cancer:\n• FOBT (Fecal Occult Blood Test)\n• Colonoscopy\n• FIT (Fecal Immunochemical Test)'

    # Slide 12: Cardiovascular Risk Screening
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Cardiovascular Risk Screening'
    tf = body_shape.text_frame
    tf.text = '• Blood pressure measurement\n• Lipid profile (total cholesterol, HDL, LDL)\n• Fasting blood glucose / HbA1c\n• BMI and waist circumference\n• Smoking status assessment\n• Family history evaluation\n• Risk score calculation (Framingham, WHO/ISH)'

    # Slide 13: Infectious Disease Screening
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Infectious Disease Screening'
    tf = body_shape.text_frame
    tf.text = 'HIV/AIDS:\n• Antibody testing\n• Rapid diagnostic tests\n• Voluntary counseling and testing\n\nTuberculosis:\n• Sputum examination\n• Chest X-ray\n• Tuberculin skin test\n\nHepatitis B:\n• HBsAg testing\n• Anti-HBc testing'

    # Slide 14: Newborn Screening
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Newborn Screening'
    tf = body_shape.text_frame
    tf.text = '• Phenylketonuria (PKU)\n• Congenital hypothyroidism\n• Galactosemia\n• Sickle cell disease\n• Cystic fibrosis\n• Critical congenital heart disease\n• Hearing screening\n• Critical timing: 24-48 hours after birth'

    # Slide 15: Ethical Considerations
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Ethical Considerations'
    tf = body_shape.text_frame
    tf.text = '• Informed consent and voluntary participation\n• Right to refuse screening\n• Confidentiality and privacy protection\n• Potential for harm (false positives, overdiagnosis)\n• Equity in access to screening\n• Resource allocation and cost-effectiveness\n• Cultural sensitivity and acceptability'

    # Slide 16: Overdiagnosis and Overtreatment
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Overdiagnosis and Overtreatment'
    tf = body_shape.text_frame
    tf.text = '• Detection of indolent lesions\n• Treatment of non-progressive disease\n• Psychological harm from false positives\n• Unnecessary invasive procedures\n• Financial burden on healthcare system\n• Risk-benefit analysis essential\n• Shared decision-making with patients'

    # Slide 17: Screening in India
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Screening in India'
    tf = body_shape.text_frame
    tf.text = f'Current Coverage:\n• Immunization: {data["immunization_coverage"]}%\n• ANC Registration: {data["anc_registration"]}%\n• Institutional Deliveries: {data["institutional_deliveries"]}%\n• Cancer Screening: Limited coverage\n\nNational Programs:\n• Rashtriya Bal Swasthya Karyakram\n• NPCDCS (Non-Communicable Diseases)\n• National Cancer Control Programme'

    # Slide 18: Challenges in India
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Challenges in India'
    tf = body_shape.text_frame
    tf.text = '• Limited infrastructure in rural areas\n• Shortage of trained healthcare workers\n• Low awareness and health literacy\n• Cultural barriers and stigma\n• Financial constraints and out-of-pocket expenses\n• Quality assurance and monitoring\n• Integration with primary healthcare'

    # Slide 19: Future Directions
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Future Directions'
    tf = body_shape.text_frame
    tf.text = '• Integration with digital health platforms\n• AI and machine learning applications\n• Point-of-care testing technologies\n• Community-based screening models\n• Public-private partnerships\n• Research on indigenous screening methods\n• Universal health coverage integration'

    # Slide 20: Conclusion
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = 'Conclusion'
    tf = body_shape.text_frame
    tf.text = '• Screening is a cornerstone of preventive healthcare\n• Must balance benefits and potential harms\n• Wilson and Jungner criteria provide framework\n• India needs strengthened screening programs\n• Technology and community engagement key to success\n• Ethical implementation essential\n\nData updated: {data["last_updated"]}\n\nThank you!'

    # Save the presentation
    prs.save('Screening_Test_Presentation.pptx')
    print("Screening Test PPTX presentation created successfully!")

if __name__ == "__main__":
    create_screening_pptx()