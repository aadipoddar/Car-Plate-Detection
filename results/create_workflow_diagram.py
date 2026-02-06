import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

# Set up a LARGER figure with transparent background
fig, ax = plt.subplots(1, 1, figsize=(24, 18))
fig.patch.set_alpha(0.0)
ax.set_xlim(0, 24)
ax.set_ylim(-6, 16)
ax.axis('off')

# Color scheme
color_data = '#E8F4F8'
color_yolo = '#FFE5E5'
color_ml = '#E5F5E5'
color_dl = '#F5E5FF'
color_eval = '#FFF5E5'
color_text = '#2C3E50'

# Box dimensions - MUCH LARGER
BOX_WIDTH = 4.0
BOX_HEIGHT = 1.4

# Function to create rounded boxes with LARGE text
def create_box(ax, x, y, width, height, text, color, fontsize=22, fontweight='bold'):
    box = FancyBboxPatch((x, y), width, height,
                         boxstyle="round,pad=0.08", 
                         edgecolor='#34495E', 
                         facecolor=color, 
                         linewidth=3)
    ax.add_patch(box)
    ax.text(x + width/2, y + height/2, text, 
            ha='center', va='center', 
            fontsize=fontsize, 
            fontweight=fontweight,
            color=color_text,
            wrap=True)
    return (x, y, width, height)  # Return box coordinates for arrow connections

# Function to create arrows with THICKER lines
def create_arrow(ax, x1, y1, x2, y2):
    arrow = FancyArrowPatch((x1, y1), (x2, y2),
                           arrowstyle='->,head_width=0.5,head_length=0.4',
                           color='#34495E',
                           linewidth=3.5,
                           connectionstyle="arc3,rad=0")
    ax.add_patch(arrow)

# Title - MUCH LARGER
ax.text(12, 15, 'License Plate Detection - Model Workflow', 
        ha='center', va='center', 
        fontsize=36, fontweight='bold', color=color_text)

# ============ DATA INPUT SECTION (Left Column) ============
# Box positions for data section
data_x = 1.0

create_box(ax, data_x, 12.5, BOX_WIDTH, BOX_HEIGHT, 'Dataset\n433 Images', color_data, 24)
create_arrow(ax, data_x + BOX_WIDTH/2, 12.5, data_x + BOX_WIDTH/2, 11.5)  # Bottom of box to top of next

create_box(ax, data_x, 10.0, BOX_WIDTH, BOX_HEIGHT, 'XML Annotation\nParsing', color_data, 22)
create_arrow(ax, data_x + BOX_WIDTH/2, 10.0, data_x + BOX_WIDTH/2, 9.0)

create_box(ax, data_x, 7.5, BOX_WIDTH, BOX_HEIGHT, 'Data Splitting\n64%-16%-20%', color_data, 20)

# Center of data splitting box for branching arrows
data_center_x = data_x + BOX_WIDTH/2
data_bottom_y = 7.5

# ============ BRANCHING ARROWS TO THREE TRACKS ============
# Arrow from data splitting to Track 1 (YOLO)
track1_x = 6.0
create_arrow(ax, data_x + BOX_WIDTH, 8.2, track1_x, 8.2)
create_arrow(ax, track1_x + BOX_WIDTH/2, 8.2, track1_x + BOX_WIDTH/2, 7.5)

# Arrow from data splitting to Track 2 (ML)
track2_x = 12.5
create_arrow(ax, data_x + BOX_WIDTH, 8.2, track2_x + BOX_WIDTH/2, 8.2)
create_arrow(ax, track2_x + BOX_WIDTH/2, 8.2, track2_x + BOX_WIDTH/2, 7.5)

# Arrow from data splitting to Track 3 (DL)
track3_x = 19.0
create_arrow(ax, data_x + BOX_WIDTH, 8.2, track3_x + BOX_WIDTH/2, 8.2)
create_arrow(ax, track3_x + BOX_WIDTH/2, 8.2, track3_x + BOX_WIDTH/2, 7.5)

# ============ TRACK 1: YOLO MODELS ============
ax.text(track1_x + BOX_WIDTH/2, 9.5, 'Track 1: YOLO', 
        ha='center', va='center', 
        fontsize=20, fontweight='bold', color=color_text,
        bbox=dict(boxstyle='round,pad=0.4', facecolor=color_yolo, edgecolor='#34495E', linewidth=3))

create_box(ax, track1_x, 6.0, BOX_WIDTH, BOX_HEIGHT, 'YOLO Format\nConversion', color_yolo, 20)
create_arrow(ax, track1_x + BOX_WIDTH/2, 6.0, track1_x + BOX_WIDTH/2, 5.0)

create_box(ax, track1_x, 3.5, BOX_WIDTH, BOX_HEIGHT, 'YOLOv8n', color_yolo, 24)
create_arrow(ax, track1_x + BOX_WIDTH/2, 3.5, track1_x + BOX_WIDTH/2, 2.5)

create_box(ax, track1_x, 1.0, BOX_WIDTH, BOX_HEIGHT, 'YOLOv11n', color_yolo, 24)
create_arrow(ax, track1_x + BOX_WIDTH/2, 1.0, track1_x + BOX_WIDTH/2, 0.0)

create_box(ax, track1_x, -1.5, BOX_WIDTH, BOX_HEIGHT, 'YOLOv11s', color_yolo, 24)

# ============ TRACK 2: DINOv2 + ML ============
ax.text(track2_x + BOX_WIDTH/2, 9.5, 'Track 2: DINOv2+ML', 
        ha='center', va='center', 
        fontsize=20, fontweight='bold', color=color_text,
        bbox=dict(boxstyle='round,pad=0.4', facecolor=color_ml, edgecolor='#34495E', linewidth=3))

create_box(ax, track2_x, 6.0, BOX_WIDTH, BOX_HEIGHT, 'DINOv2\nFeatures', color_ml, 22)
create_arrow(ax, track2_x + BOX_WIDTH/2, 6.0, track2_x + BOX_WIDTH/2, 5.0)

create_box(ax, track2_x, 3.5, BOX_WIDTH, BOX_HEIGHT, 'PCA\nReduction', color_ml, 22)
create_arrow(ax, track2_x + BOX_WIDTH/2, 3.5, track2_x + BOX_WIDTH/2, 2.5)

create_box(ax, track2_x, 1.0, BOX_WIDTH, BOX_HEIGHT, 'SVM', color_ml, 26)
create_arrow(ax, track2_x + BOX_WIDTH/2, 1.0, track2_x + BOX_WIDTH/2, 0.0)

create_box(ax, track2_x, -1.5, BOX_WIDTH, BOX_HEIGHT, 'XGBoost', color_ml, 24)

# ============ TRACK 3: DEEP LEARNING ============
ax.text(track3_x + BOX_WIDTH/2, 9.5, 'Track 3: DL', 
        ha='center', va='center', 
        fontsize=20, fontweight='bold', color=color_text,
        bbox=dict(boxstyle='round,pad=0.4', facecolor=color_dl, edgecolor='#34495E', linewidth=3))

create_box(ax, track3_x, 6.0, BOX_WIDTH, BOX_HEIGHT, 'Image\nPreprocessing', color_dl, 22)
create_arrow(ax, track3_x + BOX_WIDTH/2, 6.0, track3_x + BOX_WIDTH/2, 5.0)

create_box(ax, track3_x, 3.5, BOX_WIDTH, BOX_HEIGHT, 'VGG16', color_dl, 26)
create_arrow(ax, track3_x + BOX_WIDTH/2, 3.5, track3_x + BOX_WIDTH/2, 2.5)

create_box(ax, track3_x, 1.0, BOX_WIDTH, BOX_HEIGHT, 'ResNet50', color_dl, 24)
create_arrow(ax, track3_x + BOX_WIDTH/2, 1.0, track3_x + BOX_WIDTH/2, 0.0)

create_box(ax, track3_x, -1.5, BOX_WIDTH, BOX_HEIGHT, 'Custom CNN', color_dl, 24)

# ============ FINAL EVALUATION BOX ============
eval_width = 16.0
eval_x = 5.0  # Wider box spanning all three tracks
eval_box_y = -5.0  # Moved further down for clear arrow space
eval_box_top = eval_box_y + BOX_HEIGHT  # Top edge of eval box = -3.6

create_box(ax, eval_x, eval_box_y, eval_width, BOX_HEIGHT, 'Model Evaluation & Comparison', color_eval, 24, 'bold')

# ============ CONVERGING ARROWS TO EVALUATION ============
# Bottom boxes are at y=-1.5, so their bottom edge is at y = -1.5
# Top of eval box is at eval_box_y + BOX_HEIGHT = -3.6

# Arrow from Track 1 (YOLOv11s) - from bottom of box to top of eval box
create_arrow(ax, track1_x + BOX_WIDTH/2, -1.5, track1_x + BOX_WIDTH/2, eval_box_top)

# Arrow from Track 2 (XGBoost) - from bottom of box to top of eval box
create_arrow(ax, track2_x + BOX_WIDTH/2, -1.5, track2_x + BOX_WIDTH/2, eval_box_top)

# Arrow from Track 3 (Custom CNN) - from bottom of box to top of eval box
create_arrow(ax, track3_x + BOX_WIDTH/2, -1.5, track3_x + BOX_WIDTH/2, eval_box_top)

# ============ LEGEND - LARGER ============
legend_y = 14.0
legend_x_start = 6.0
legend_spacing = 3.5

for i, (label, color) in enumerate([
    ('Data', color_data),
    ('YOLO', color_yolo),
    ('ML', color_ml),
    ('DL', color_dl),
    ('Result', color_eval)
]):
    x_pos = legend_x_start + (i * legend_spacing)
    legend_box = mpatches.Rectangle((x_pos, legend_y), 0.5, 0.4, 
                                   facecolor=color, 
                                   edgecolor='#34495E',
                                   linewidth=2)
    ax.add_patch(legend_box)
    ax.text(x_pos + 0.7, legend_y + 0.2, label, 
           ha='left', va='center', 
           fontsize=20, color=color_text, fontweight='bold')

# Save with transparent background
plt.tight_layout()
plt.savefig('Model_Workflow_Diagram.png', 
            dpi=300, 
            bbox_inches='tight', 
            transparent=True,
            facecolor='none',
            edgecolor='none')
print("✅ Workflow diagram created successfully!")
print("   File: Model_Workflow_Diagram.png")
print("   Size: 24x18 inches @ 300 DPI")
print("   Background: Transparent")
print("   Text: Large font sizes (20-36pt)")
print("   Boxes: 4.0 x 1.4 units")
print("   Arrows: Properly connected to boxes")
plt.show()
