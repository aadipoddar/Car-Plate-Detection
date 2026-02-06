"""
Script to create a PowerPoint presentation for the Car License Plate Detection research paper.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
import os

def add_title_slide(prs, title, subtitle):
    """Add a title slide."""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER
    
    # Add subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(1))
    tf = subtitle_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(16)
    p.alignment = PP_ALIGN.CENTER
    
    return slide

def add_content_slide(prs, title, content_items):
    """Add a content slide with bullet points."""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(26)
    p.font.bold = True
    
    # Add content
    content_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.2), Inches(9), Inches(5.5))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    for i, item in enumerate(content_items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f"• {item}"
        p.font.size = Pt(14)
        p.space_after = Pt(6)
    
    return slide

def add_table_slide(prs, title, headers, data):
    """Add a slide with a table."""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(26)
    p.font.bold = True
    
    # Add table
    rows = len(data) + 1
    cols = len(headers)
    
    # Calculate appropriate table size based on number of rows
    table_height = min(Inches(0.35 * rows), Inches(5.5))
    
    table = slide.shapes.add_table(rows, cols, Inches(0.3), Inches(1.2), Inches(9.4), table_height).table
    
    # Set headers
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        cell.text_frame.paragraphs[0].font.bold = True
        cell.text_frame.paragraphs[0].font.size = Pt(10)
    
    # Set data
    for row_idx, row_data in enumerate(data):
        for col_idx, cell_data in enumerate(row_data):
            cell = table.cell(row_idx + 1, col_idx)
            cell.text = str(cell_data)
            cell.text_frame.paragraphs[0].font.size = Pt(9)
    
    return slide

def add_image_slide(prs, title, image_path):
    """Add a slide with an image."""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(26)
    p.font.bold = True
    
    # Add image if it exists
    if os.path.exists(image_path):
        # Center the image
        slide.shapes.add_picture(image_path, Inches(1), Inches(1.2), width=Inches(8), height=Inches(5.5))
    
    return slide

def add_reference_slide(prs, title, references):
    """Add a reference slide."""
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(9), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(26)
    p.font.bold = True
    
    # Add references
    content_box = slide.shapes.add_textbox(Inches(0.3), Inches(1.0), Inches(9.4), Inches(5.8))
    tf = content_box.text_frame
    tf.word_wrap = True
    
    for i, ref in enumerate(references):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = ref
        p.font.size = Pt(11)
        p.space_after = Pt(8)
    
    return slide

def create_presentation():
    """Create the complete presentation."""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title/Abstract
    slide = add_title_slide(
        prs,
        "Comparative Analysis of Machine Learning and Deep Learning Approaches for Automatic License Plate Detection",
        "A Comprehensive Study of Ten Models Across Three Paradigms"
    )
    # Add abstract content
    abstract_box = slide.shapes.add_textbox(Inches(0.5), Inches(5), Inches(9), Inches(2))
    tf = abstract_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "Abstract: This research presents a comprehensive comparative study of ten different approaches across three methodological paradigms for automatic license plate detection. We evaluate YOLO-based object detection models (YOLOv8n, YOLOv11n, YOLOv11s), traditional machine learning classifiers with DINOv2 feature extraction (SVM, Random Forest, XGBoost, LightGBM), and deep convolutional neural networks (Custom CNN, VGG16, ResNet50). Using a dataset of 433 annotated vehicle images, results demonstrate that YOLOv11n achieved the highest mAP50 of 0.996, while SVM with Vision Transformer features achieved classification accuracy of 0.964."
    p.font.size = Pt(13)
    p.alignment = PP_ALIGN.CENTER
    
    # Slide 2: Introduction & Motivation
    add_content_slide(prs, "Introduction & Motivation", [
        "License plate detection is critical for intelligent transportation systems",
        "Applications: Traffic monitoring, parking management, toll collection, security surveillance",
        "Challenge: Handling various environmental conditions and image quality variations",
        "   - Varying lighting, viewing angles, occlusions, weather effects",
        "   - Motion blur, low-resolution cameras, complex backgrounds",
        "Research Gap: Limited systematic comparison of multiple ML approaches",
        "Our Contribution:",
        "   - Comprehensive comparison of 10 models across 3 paradigms",
        "   - Rigorous experimental methodology with consistent evaluation",
        "   - Practical guidance for model selection based on deployment scenarios"
    ])
    
    # Slide 3: Dataset & Preprocessing
    add_content_slide(prs, "Dataset & Preprocessing", [
        "Dataset: Car Plate Detection from Kaggle (433 annotated vehicle images)",
        "   - Pascal VOC format annotations with bounding box coordinates",
        "   - Average resolution: 425×292 pixels",
        "   - Average license plate size: 103×37 pixels",
        "Data Split: Training (64%), Validation (16%), Test (20%)",
        "   - 276 training, 70 validation, 87 test images",
        "   - Stratified sampling based on bounding box areas",
        "Preprocessing:",
        "   - YOLO: Convert annotations to YOLO format, normalize coordinates",
        "   - Deep Learning: Resize to 224×224, ImageNet normalization",
        "   - DINOv2: Compatible preprocessing for feature extraction"
    ])
    
    # Slide 4: Methodology - Three Paradigms
    add_content_slide(prs, "Methodology: Three Modeling Paradigms", [
        "Track 1: YOLO-Based Object Detection",
        "   - YOLOv8n, YOLOv11n, YOLOv11s with pre-trained COCO weights",
        "   - Fine-tuned for license plate detection",
        "   - Image size: 416×416, batch size: 4-8, epochs: 50 with early stopping",
        "Track 2: Traditional ML with DINOv2 Features",
        "   - DINOv2-ViT-Small for self-supervised feature extraction (384 features)",
        "   - PCA dimensionality reduction: 384 → 128 (97.57% variance retained)",
        "   - Classifiers: SVM, Random Forest, XGBoost, LightGBM",
        "   - GridSearchCV for hyperparameter tuning",
        "Track 3: Deep Learning with Transfer Learning",
        "   - VGG16, ResNet50 (ImageNet pre-trained), Custom CNN from scratch",
        "   - Freeze convolutional layers, train classification head only",
        "   - Adam optimizer, learning rate: 0.001, 15-20 epochs"
    ])
    
    # Slide 5: Model Workflow Diagram
    add_image_slide(prs, "Model Workflow Diagram", "results/Model_Workflow_Diagram.png")
    
    # Slide 6: Results - Model Performance Comparison
    model_data = [
        ["YOLOv11n", "0.996", "mAP50", "63 min", "2.6M"],
        ["YOLOv11s", "0.994", "mAP50", "228 min", "9.1M"],
        ["YOLOv8n", "0.966", "mAP50", "45 min", "3.2M"],
        ["SVM + ViT", "0.964", "Accuracy", "~4 sec", "-"],
        ["XGBoost + ViT", "0.942", "Accuracy", "~53 sec", "-"],
        ["VGG16", "0.936", "Accuracy", "~74 min", "8,194"],
        ["ResNet50", "0.925", "Accuracy", "~26 min", "4,098"],
        ["Random Forest + ViT", "0.885", "Accuracy", "~15 sec", "-"],
        ["LightGBM + ViT", "0.873", "Accuracy", "~9 sec", "-"],
        ["Custom CNN", "0.852", "Accuracy", "~20 min", "25.4M"]
    ]
    add_table_slide(prs, "Results: Model Performance Comparison", 
                   ["Model", "Score", "Metric", "Training Time", "Parameters"],
                   model_data)
    
    # Slide 7: Performance Visualization
    add_image_slide(prs, "Model Performance Comparison", "results/Model_Performance_Comparison.png")
    
    # Slide 8: Category Performance & Training Time Analysis
    add_image_slide(prs, "Category Performance & Training Time", "results/Training_Time_vs_Performance.png")
    
    # Slide 9: Feature Engineering & Correlation Matrix
    add_content_slide(prs, "Feature Engineering & Correlation Analysis", [
        "DINOv2 Vision Transformer for Feature Extraction:",
        "   - Self-supervised learning from 142M images (no manual labeling)",
        "   - 12-layer transformer architecture, 384-dimensional feature vectors",
        "   - Captures texture, shape, color patterns, spatial arrangements",
        "Principal Component Analysis (PCA):",
        "   - Compressed 384 → 128 dimensions (66.7% reduction)",
        "   - Retained 97.57% of important information",
        "   - Benefits: Faster training, reduced memory, less overfitting",
        "Correlation Matrix of Top 20 Components:",
        "   - Very low average correlation (0.12) between components",
        "   - Confirms PCA identified independent, non-redundant patterns",
        "   - Bounding box area showed strongest correlation (0.58) with labels"
    ])
    
    # Slide 10: Correlation Matrix Image
    add_image_slide(prs, "Correlation Matrix of Principal Components", "results/Correlation_Matrix.png")
    
    # Slide 11: Discussion & Practical Insights
    add_content_slide(prs, "Discussion & Practical Insights", [
        "Key Findings:",
        "   - YOLOv11n: Best object detection (0.996 mAP50), near-perfect detection",
        "   - SVM + DINOv2: Best classification (0.964 accuracy), fastest training (4 sec)",
        "   - Transfer learning far superior to training from scratch (93.6% vs 85.2%)",
        "   - Minimal improvement from nano to small YOLO (0.996 vs 0.994)",
        "Model Selection Guidelines:",
        "   - Cloud-based, maximum accuracy → YOLOv11n",
        "   - Edge devices, real-time → YOLOv8n (faster, good accuracy)",
        "   - Explainable AI, fast training → SVM + DINOv2",
        "   - Deep learning infrastructure → VGG16/ResNet50",
        "Limitations:",
        "   - Performance drop on very small plates (<500 px²)",
        "   - Custom CNN overfitting despite regularization"
    ])
    
    # Slide 12: Conclusion & Future Work
    add_content_slide(prs, "Conclusion & Future Work", [
        "Conclusion:",
        "   - Comprehensive evaluation of 10 models across 3 paradigms",
        "   - YOLOv11n: Top performer for object detection (mAP50 = 0.996)",
        "   - SVM + DINOv2: Excellent classification accuracy (0.964) with fast training",
        "   - Transfer learning essential for data-limited scenarios",
        "   - Lightweight models can match larger models for focused tasks",
        "Future Directions:",
        "   - Ensemble methods combining top models",
        "   - Advanced data augmentation (AutoAugment)",
        "   - Model compression: knowledge distillation, pruning, quantization",
        "   - End-to-end system: detection + OCR character recognition",
        "   - Larger, more diverse datasets (different countries, weather)",
        "   - Adversarial robustness evaluation and defense mechanisms"
    ])
    
    # Slide 13: References (Part 1)
    references_1 = [
        "1. Redmon, J., et al. (2016). \"You Only Look Once: Unified, Real-Time Object Detection.\" CVPR.",
        "2. Ren, S., et al. (2015). \"Faster R-CNN: Towards Real-Time Object Detection with Region Proposal Networks.\" NIPS.",
        "3. Simonyan, K., & Zisserman, A. (2015). \"Very Deep Convolutional Networks for Large-Scale Image Recognition.\" ICLR.",
        "4. He, K., et al. (2016). \"Deep Residual Learning for Image Recognition.\" CVPR.",
        "5. Oquab, M., et al. (2023). \"DINOv2: Learning Robust Visual Features without Supervision.\" arXiv.",
        "6. Cortes, C., & Vapnik, V. (1995). \"Support-Vector Networks.\" Machine Learning.",
        "7. Breiman, L. (2001). \"Random Forests.\" Machine Learning.",
        "8. Chen, T., & Guestrin, C. (2016). \"XGBoost: A Scalable Tree Boosting System.\" KDD."
    ]
    add_reference_slide(prs, "References (1/2)", references_1)
    
    # Slide 14: References (Part 2)
    references_2 = [
        "9. Ke, G., et al. (2017). \"LightGBM: A Highly Efficient Gradient Boosting Decision Tree.\" NIPS.",
        "10. Deng, J., et al. (2009). \"ImageNet: A Large-Scale Hierarchical Image Database.\" CVPR.",
        "11. Lin, T-Y., et al. (2014). \"Microsoft COCO: Common Objects in Context.\" ECCV.",
        "12. Everingham, M., et al. (2010). \"The Pascal Visual Object Classes Challenge.\" IJCV.",
        "13. Jocher, G., et al. (2023). \"Ultralytics YOLOv8.\" GitHub repository.",
        "14. Silva, S. M., & Jung, C. R. (2018). \"License Plate Detection and Recognition in Unconstrained Scenarios.\" ECCV.",
        "15. Laroca, R., et al. (2019). \"A Robust Real-Time Automatic License Plate Recognition Based on the YOLO Detector.\" IJCNN."
    ]
    add_reference_slide(prs, "References (2/2)", references_2)
    
    # Save presentation
    prs.save('Car_License_Plate_Detection_Presentation.pptx')
    print("Presentation created successfully: Car_License_Plate_Detection_Presentation.pptx")

if __name__ == "__main__":
    create_presentation()
