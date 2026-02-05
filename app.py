import os
import glob
from gemini import analyze_package_vision

def run_demo():
    # 1. Look for images in your samples folder
    sample_images = glob.glob("/Users/ekaanshjain/Desktop/image.jpg") + glob.glob("/Users/ekaanshjain/Desktop/*.jpg")
    
    if not sample_images:
        print("❌ No images found in the 'samples/' folder. Please add some!")
        return

    print(f"🚀 Found {len(sample_images)} images. Starting FSSAI Audit...\n")

    for img_path in sample_images:
        print(f"--- Analyzing: {os.path.basename(img_path)} ---")
        try:
            # 2. Run the audit
            result = analyze_package_vision(img_path)
            
            # 3. Print the results clearly
            print(f"📦 Product: {result.product_info.product_name}")
            print(f"⚖️ Risk Score: {result.overall_risk_score}/100")
            print(f"📝 Summary: {result.summary}\n")
            
            if result.risks:
                print("⚠️  Flagged Risks:")
                for risk in result.risks:
                    print(f"  - [{risk.severity.upper()}] {risk.issue}")
                    print(f"    Action: {risk.suggested_action}")
            else:
                print("✅ No major risks detected.")
            
            print("\n" + "="*40 + "\n")

        except Exception as e:
            print(f"❌ Error analyzing {img_path}: {e}\n")

if __name__ == "__main__":
    run_demo()