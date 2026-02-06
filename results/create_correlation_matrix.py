import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from PIL import Image
import torch
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Load DINOv2 model
print("Loading DINOv2 model...")
dinov2_model = torch.hub.load('facebookresearch/dinov2', 'dinov2_vits14')
dinov2_model.eval()

# Image preprocessing
from torchvision import transforms
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

# Load images from dataset
image_folder = r'c:\dev\Mini Project\Car Plate\dataset\images'
image_files = [f for f in os.listdir(image_folder) if f.endswith(('.png', '.jpg', '.jpeg'))][:100]  # Use first 100 images for speed

print(f"Processing {len(image_files)} images...")
features_list = []

for idx, img_file in enumerate(image_files):
    if idx % 20 == 0:
        print(f"Processing image {idx+1}/{len(image_files)}...")
    
    img_path = os.path.join(image_folder, img_file)
    img = Image.open(img_path).convert('RGB')
    img_tensor = transform(img).unsqueeze(0)
    
    with torch.no_grad():
        features = dinov2_model(img_tensor)
    
    features_list.append(features.squeeze().numpy())

# Convert to numpy array
features_array = np.array(features_list)
print(f"Extracted features shape: {features_array.shape}")

# Apply PCA
print("Applying PCA...")
pca = PCA(n_components=128)
features_pca = pca.fit_transform(features_array)
print(f"PCA features shape: {features_pca.shape}")
print(f"Variance retained: {pca.explained_variance_ratio_.sum():.4f}")

# Calculate correlation matrix for top 20 components
print("Calculating correlation matrix...")
features_df = pd.DataFrame(features_pca[:, :20], 
                           columns=[f'PC{i+1}' for i in range(20)])
correlation_matrix = features_df.corr()

# Create visualization
print("Creating correlation matrix visualization...")
fig, ax = plt.subplots(figsize=(14, 12))

# Create heatmap
sns.heatmap(correlation_matrix, 
            annot=True, 
            fmt='.2f', 
            cmap='coolwarm', 
            center=0,
            square=True,
            linewidths=0.5,
            cbar_kws={"shrink": 0.8},
            annot_kws={'size': 8},
            vmin=-1, 
            vmax=1,
            ax=ax)

ax.set_title('Correlation Matrix of Top 20 Principal Components\n(DINOv2 Features after PCA)', 
             fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Principal Components', fontsize=12, fontweight='bold')
ax.set_ylabel('Principal Components', fontsize=12, fontweight='bold')

# Rotate labels for better readability
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)

plt.tight_layout()

# Save the figure
output_file = r'c:\dev\Mini Project\Car Plate\Correlation_Matrix.png'
plt.savefig(output_file, dpi=300, bbox_inches='tight', facecolor='white')
print(f"\n✅ Correlation matrix saved: {output_file}")

# Calculate and print statistics
avg_corr = correlation_matrix.values[np.triu_indices_from(correlation_matrix.values, k=1)].mean()
print(f"\nStatistics:")
print(f"- Average correlation coefficient: {avg_corr:.4f}")
print(f"- Minimum correlation: {correlation_matrix.min().min():.4f}")
print(f"- Maximum correlation (excluding diagonal): {correlation_matrix.values[np.triu_indices_from(correlation_matrix.values, k=1)].max():.4f}")
print(f"- Variance explained by 128 PCs: {pca.explained_variance_ratio_.sum():.4f}")

plt.close()
print("\n✅ Done!")
