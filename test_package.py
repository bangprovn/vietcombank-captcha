#!/usr/bin/env python3
"""Test script to verify the package works correctly."""

import sys
from pathlib import Path

# Add package to path for testing before installation
sys.path.insert(0, str(Path(__file__).parent / "src"))

from vietcombank_captcha import VietcombankCaptcha, predict

def test_package():
    """Test the package functionality."""
    print("Testing vietcombank-captcha package...")
    print("-" * 50)
    
    # Test initialization
    print("1. Testing predictor initialization...")
    try:
        predictor = VietcombankCaptcha()
        print("   ✓ Predictor initialized successfully")
    except Exception as e:
        print(f"   ✗ Failed to initialize: {e}")
        return False
    
    # Test with a sample image
    test_image = Path(__file__).parent / "test_img.png"
    if test_image.exists():
        print(f"\n2. Testing prediction on {test_image.name}...")
        try:
            # Test simple prediction
            code = predictor.predict(str(test_image))
            print(f"   ✓ Predicted code: {code}")
            
            # Test prediction with confidence
            code, confidences = predictor.predict_with_confidence(str(test_image))
            print(f"   ✓ Code with confidence: {code}")
            print(f"     Confidence scores: {[f'{c:.3f}' for c in confidences]}")
            
            # Test convenience function
            code2 = predict(str(test_image))
            print(f"   ✓ Convenience function result: {code2}")
            
        except Exception as e:
            print(f"   ✗ Prediction failed: {e}")
            return False
    else:
        print(f"\n2. Test image not found at {test_image}")
        print("   Skipping prediction test")
    
    print("\n" + "=" * 50)
    print("All tests passed! Package is ready for use.")
    return True

if __name__ == "__main__":
    success = test_package()
    sys.exit(0 if success else 1)