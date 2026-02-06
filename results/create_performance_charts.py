import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from matplotlib.patches import Rectangle

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Data from the updated results
models = {
    'YOLO': {
        'YOLOv8n': 0.966,
        'YOLOv11n': 0.996,
        'YOLOv11s': 0.994
    },
    'Traditional ML': {
        'SVM': 0.964,
        'Random Forest': 0.885,
        'XGBoost': 0.942,
        'LightGBM': 0.873
    },
    'Deep Learning': {
        'Custom CNN': 0.852,
        'VGG16': 0.936,
        'ResNet50': 0.925
    }
}

training_times = {
    'YOLOv8n': 45, 'YOLOv11n': 63, 'YOLOv11s': 228,
    'SVM': 0.067, 'Random Forest': 0.25, 'XGBoost': 0.883, 'LightGBM': 0.15,
    'Custom CNN': 20, 'VGG16': 74, 'ResNet50': 26
}

# Colors for categories
colors = {
    'YOLO': '#FFB6C1',  # Pink
    'Traditional ML': '#90EE90',  # Green
    'Deep Learning': '#DDA0DD'  # Purple
}

# ============= CHART 1: Overall Model Performance Comparison =============
fig1, ax1 = plt.subplots(figsize=(14, 8))

all_models = []
all_scores = []
all_colors = []
categories_labels = []

for category, models_dict in models.items():
    for model, score in models_dict.items():
        all_models.append(model)
        all_scores.append(score)
        all_colors.append(colors[category])
        categories_labels.append(category)

bars = ax1.barh(all_models, all_scores, color=all_colors, edgecolor='black', linewidth=1.5)

# Add value labels on bars
for i, (bar, score) in enumerate(zip(bars, all_scores)):
    ax1.text(score + 0.005, bar.get_y() + bar.get_height()/2, 
             f'{score:.3f}', 
             va='center', ha='left', fontsize=11, fontweight='bold')

ax1.set_xlabel('Performance Score (mAP50 for YOLO, Accuracy for others)', fontsize=13, fontweight='bold')
ax1.set_title('Comprehensive Model Performance Comparison\nLicense Plate Detection', 
              fontsize=16, fontweight='bold', pad=20)
ax1.set_xlim(0.80, 1.01)
ax1.grid(axis='x', alpha=0.3, linestyle='--')

# Add legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=colors[cat], edgecolor='black', label=cat) 
                   for cat in colors.keys()]
ax1.legend(handles=legend_elements, loc='lower right', fontsize=11, framealpha=0.9)

plt.tight_layout()
plt.savefig('Model_Performance_Comparison.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✅ Chart 1: Model Performance Comparison saved!")

# ============= CHART 2: Category-wise Performance =============
fig2, ax2 = plt.subplots(figsize=(12, 7))

categories = list(models.keys())
category_averages = [np.mean(list(models[cat].values())) for cat in categories]
category_best = [max(models[cat].values()) for cat in categories]
category_worst = [min(models[cat].values()) for cat in categories]

x = np.arange(len(categories))
width = 0.25

bars1 = ax2.bar(x - width, category_averages, width, label='Average', 
                color='#4CAF50', edgecolor='black', linewidth=1.5)
bars2 = ax2.bar(x, category_best, width, label='Best', 
                color='#2196F3', edgecolor='black', linewidth=1.5)
bars3 = ax2.bar(x + width, category_worst, width, label='Worst', 
                color='#FF9800', edgecolor='black', linewidth=1.5)

# Add value labels
for bars in [bars1, bars2, bars3]:
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 0.005,
                f'{height:.3f}', ha='center', va='bottom', fontsize=10, fontweight='bold')

ax2.set_ylabel('Performance Score', fontsize=13, fontweight='bold')
ax2.set_title('Category-wise Performance Analysis', fontsize=16, fontweight='bold', pad=20)
ax2.set_xticks(x)
ax2.set_xticklabels(categories, fontsize=12)
ax2.legend(fontsize=11, loc='lower right')
ax2.set_ylim(0.80, 1.02)
ax2.grid(axis='y', alpha=0.3, linestyle='--')

plt.tight_layout()
plt.savefig('Category_Performance_Analysis.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✅ Chart 2: Category Performance Analysis saved!")

# ============= CHART 3: Training Time vs Performance =============
fig3, ax3 = plt.subplots(figsize=(12, 8))

for category, models_dict in models.items():
    model_names = list(models_dict.keys())
    performances = list(models_dict.values())
    times = [training_times[m] for m in model_names]
    
    ax3.scatter(times, performances, s=300, alpha=0.7, 
               color=colors[category], edgecolors='black', linewidth=2,
               label=category, zorder=3)
    
    # Add model labels
    for model, time, perf in zip(model_names, times, performances):
        ax3.annotate(model, (time, perf), 
                    xytext=(8, 5), textcoords='offset points',
                    fontsize=9, fontweight='bold',
                    bbox=dict(boxstyle='round,pad=0.3', facecolor=colors[category], 
                             alpha=0.3, edgecolor='black'))

ax3.set_xlabel('Training Time (minutes)', fontsize=13, fontweight='bold')
ax3.set_ylabel('Performance Score', fontsize=13, fontweight='bold')
ax3.set_title('Training Time vs Performance Trade-off', fontsize=16, fontweight='bold', pad=20)
ax3.set_xscale('log')
ax3.grid(True, alpha=0.3, linestyle='--', which='both')
ax3.legend(fontsize=11, loc='lower right', framealpha=0.9)
ax3.set_ylim(0.84, 1.005)

plt.tight_layout()
plt.savefig('Training_Time_vs_Performance.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✅ Chart 3: Training Time vs Performance saved!")

# ============= CHART 4: Grouped Bar Chart by Category =============
fig4, ax4 = plt.subplots(figsize=(14, 8))

# Prepare data for grouped bars
max_models_in_category = max(len(models[cat]) for cat in categories)
x = np.arange(len(categories))
bar_width = 0.15
offsets = np.linspace(-bar_width * 1.5, bar_width * 1.5, max_models_in_category)

# Plot bars for each model within categories
for cat_idx, category in enumerate(categories):
    models_in_cat = list(models[category].keys())
    scores_in_cat = list(models[category].values())
    
    for model_idx, (model, score) in enumerate(zip(models_in_cat, scores_in_cat)):
        bar = ax4.bar(cat_idx + offsets[model_idx], score, bar_width, 
                     label=model if cat_idx == 0 or model not in ['SVM', 'Random Forest', 'XGBoost', 'LightGBM'] else "",
                     color=colors[category], alpha=0.7 + model_idx*0.1,
                     edgecolor='black', linewidth=1.2)
        
        # Add value labels
        ax4.text(cat_idx + offsets[model_idx], score + 0.005, f'{score:.3f}',
                ha='center', va='bottom', fontsize=9, fontweight='bold', rotation=0)

ax4.set_ylabel('Performance Score', fontsize=13, fontweight='bold')
ax4.set_title('Model Performance Grouped by Category', fontsize=16, fontweight='bold', pad=20)
ax4.set_xticks(x)
ax4.set_xticklabels(categories, fontsize=12, fontweight='bold')
ax4.set_ylim(0.82, 1.02)
ax4.grid(axis='y', alpha=0.3, linestyle='--')

# Create custom legend
from matplotlib.lines import Line2D
legend_elements = []
for category in categories:
    for model in models[category].keys():
        legend_elements.append(Line2D([0], [0], marker='s', color='w', 
                                     markerfacecolor=colors[category], markersize=10,
                                     label=model, markeredgecolor='black', markeredgewidth=1))

ax4.legend(handles=legend_elements, loc='lower right', ncol=2, fontsize=9, framealpha=0.9)

plt.tight_layout()
plt.savefig('Models_Grouped_by_Category.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✅ Chart 4: Models Grouped by Category saved!")

# ============= CHART 5: Performance Heatmap =============
fig5, ax5 = plt.subplots(figsize=(10, 8))

# Create matrix for heatmap
all_model_names = []
all_scores_matrix = []

for category in categories:
    for model, score in models[category].items():
        all_model_names.append(f"{model}\n({category})")
        all_scores_matrix.append(score)

# Reshape for heatmap display
scores_array = np.array(all_scores_matrix).reshape(-1, 1)

im = ax5.imshow(scores_array, cmap='RdYlGn', aspect='auto', vmin=0.85, vmax=1.0)

# Set ticks
ax5.set_yticks(np.arange(len(all_model_names)))
ax5.set_yticklabels(all_model_names, fontsize=10)
ax5.set_xticks([0])
ax5.set_xticklabels(['Performance'], fontsize=12, fontweight='bold')

# Add text annotations
for i, score in enumerate(all_scores_matrix):
    text = ax5.text(0, i, f'{score:.3f}',
                   ha="center", va="center", color="black", fontsize=11, fontweight='bold')

# Add colorbar
cbar = plt.colorbar(im, ax=ax5, fraction=0.046, pad=0.04)
cbar.set_label('Performance Score', fontsize=12, fontweight='bold')

ax5.set_title('Model Performance Heatmap', fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('Performance_Heatmap.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✅ Chart 5: Performance Heatmap saved!")

# ============= CHART 6: Summary Statistics Table as Image =============
fig6, ax6 = plt.subplots(figsize=(14, 6))
ax6.axis('tight')
ax6.axis('off')

# Create summary table data
table_data = [
    ['Category', 'Model', 'Performance', 'Training Time', 'Metric Type'],
    ['YOLO', 'YOLOv8n', '0.966', '45 min', 'mAP50'],
    ['YOLO', 'YOLOv11n', '0.996', '63 min', 'mAP50'],
    ['YOLO', 'YOLOv11s', '0.994', '228 min', 'mAP50'],
    ['Traditional ML', 'SVM', '0.964', '4 sec', 'Accuracy'],
    ['Traditional ML', 'Random Forest', '0.885', '15 sec', 'Accuracy'],
    ['Traditional ML', 'XGBoost', '0.942', '53 sec', 'Accuracy'],
    ['Traditional ML', 'LightGBM', '0.873', '9 sec', 'Accuracy'],
    ['Deep Learning', 'Custom CNN', '0.852', '20 min', 'Accuracy'],
    ['Deep Learning', 'VGG16', '0.936', '74 min', 'Accuracy'],
    ['Deep Learning', 'ResNet50', '0.925', '26 min', 'Accuracy'],
]

table = ax6.table(cellText=table_data, cellLoc='center', loc='center',
                 colWidths=[0.2, 0.2, 0.15, 0.2, 0.15])

table.auto_set_font_size(False)
table.set_fontsize(11)
table.scale(1, 2.5)

# Style header row
for i in range(5):
    table[(0, i)].set_facecolor('#4CAF50')
    table[(0, i)].set_text_props(weight='bold', color='white', fontsize=12)

# Color rows by category
for i in range(1, len(table_data)):
    category = table_data[i][0]
    for j in range(5):
        if category == 'YOLO':
            table[(i, j)].set_facecolor('#FFE5E5')
        elif category == 'Traditional ML':
            table[(i, j)].set_facecolor('#E5F5E5')
        else:
            table[(i, j)].set_facecolor('#F5E5FF')

ax6.set_title('Complete Model Performance Summary', fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('Performance_Summary_Table.png', dpi=300, bbox_inches='tight', facecolor='white')
print("✅ Chart 6: Performance Summary Table saved!")

print("\n" + "="*60)
print("All performance charts created successfully!")
print("="*60)
print("\nGenerated files:")
print("1. Model_Performance_Comparison.png")
print("2. Category_Performance_Analysis.png")
print("3. Training_Time_vs_Performance.png")
print("4. Models_Grouped_by_Category.png")
print("5. Performance_Heatmap.png")
print("6. Performance_Summary_Table.png")
print("\nAll charts are ready to be included in your research paper! 📊")
