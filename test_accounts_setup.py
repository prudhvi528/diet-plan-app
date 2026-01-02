#!/usr/bin/env python3
"""
Test script to verify OpenAI and Google Cloud accounts are set up correctly.
Run this after completing the account setup process.
"""

import os
import sys

def test_openai():
    """Test OpenAI API connection"""
    print("=" * 50)
    print("Testing OpenAI API...")
    print("=" * 50)
    
    try:
        from openai import OpenAI
        
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print("❌ ERROR: OPENAI_API_KEY not set in environment")
            print("   Set it with: export OPENAI_API_KEY='sk-your-key-here'")
            return False
        
        client = OpenAI(api_key=api_key)
        
        # Test embedding generation
        print("  → Testing embedding generation...")
        response = client.embeddings.create(
            model="text-embedding-ada-002",
            input="Test diet plan query for verification"
        )
        
        embedding = response.data[0].embedding
        print(f"  ✅ Embedding generated successfully!")
        print(f"     Dimension: {len(embedding)}")
        print(f"     First 5 values: {embedding[:5]}")
        
        # Test chat completion (small test)
        print("  → Testing GPT-4 API access...")
        completion = client.chat.completions.create(
            model="gpt-4-turbo-preview",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Say 'API is working' if you can read this."}
            ],
            max_tokens=10,
            temperature=0
        )
        
        response_text = completion.choices[0].message.content
        print(f"  ✅ GPT-4 API working!")
        print(f"     Response: {response_text}")
        
        print("\n✅ OpenAI setup is complete and working!\n")
        return True
        
    except ImportError:
        print("❌ ERROR: OpenAI package not installed")
        print("   Install with: pip install openai")
        return False
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        print("   Check your API key and billing status")
        return False


def test_google_cloud():
    """Test Google Cloud Vertex AI connection"""
    print("=" * 50)
    print("Testing Google Cloud Vertex AI...")
    print("=" * 50)
    
    try:
        from google.cloud import aiplatform
        from google.cloud import storage
        
        project = os.getenv("GOOGLE_CLOUD_PROJECT")
        credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
        region = os.getenv("REGION", "us-central1")
        
        if not project:
            print("❌ ERROR: GOOGLE_CLOUD_PROJECT not set")
            print("   Set it with: export GOOGLE_CLOUD_PROJECT='your-project-id'")
            return False
        
        if not credentials_path:
            print("❌ ERROR: GOOGLE_APPLICATION_CREDENTIALS not set")
            print("   Set it with: export GOOGLE_APPLICATION_CREDENTIALS='path/to/key.json'")
            return False
        
        if not os.path.exists(credentials_path):
            print(f"❌ ERROR: Credentials file not found: {credentials_path}")
            return False
        
        # Test Vertex AI initialization
        print("  → Initializing Vertex AI...")
        aiplatform.init(
            project=project,
            location=region
        )
        print(f"  ✅ Vertex AI initialized!")
        print(f"     Project: {project}")
        print(f"     Region: {region}")
        
        # Test Cloud Storage access
        print("  → Testing Cloud Storage access...")
        storage_client = storage.Client(project=project)
        buckets = list(storage_client.list_buckets())
        print(f"  ✅ Cloud Storage accessible!")
        print(f"     Found {len(buckets)} bucket(s)")
        
        # Check for diet-plan-embeddings bucket
        bucket_names = [b.name for b in buckets]
        if "diet-plan-embeddings" in bucket_names:
            print("  ✅ Found 'diet-plan-embeddings' bucket")
        else:
            print("  ⚠️  'diet-plan-embeddings' bucket not found")
            print("     Create it with: gsutil mb -p {project} -l {region} gs://diet-plan-embeddings")
        
        print("\n✅ Google Cloud setup is complete and working!\n")
        return True
        
    except ImportError as e:
        print("❌ ERROR: Google Cloud packages not installed")
        print("   Install with: pip install google-cloud-aiplatform google-cloud-storage")
        return False
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        print("   Check your credentials and API enablement")
        return False


def check_environment():
    """Check if all required environment variables are set"""
    print("=" * 50)
    print("Checking Environment Variables...")
    print("=" * 50)
    
    required_vars = {
        "OPENAI_API_KEY": os.getenv("OPENAI_API_KEY"),
        "GOOGLE_CLOUD_PROJECT": os.getenv("GOOGLE_CLOUD_PROJECT"),
        "GOOGLE_APPLICATION_CREDENTIALS": os.getenv("GOOGLE_APPLICATION_CREDENTIALS"),
    }
    
    optional_vars = {
        "REGION": os.getenv("REGION", "us-central1 (default)"),
    }
    
    all_set = True
    for var, value in required_vars.items():
        if value:
            # Mask sensitive values
            if "KEY" in var or "CREDENTIALS" in var:
                display_value = value[:10] + "..." if len(value) > 10 else "***"
            else:
                display_value = value
            print(f"  ✅ {var}: {display_value}")
        else:
            print(f"  ❌ {var}: NOT SET")
            all_set = False
    
    print("\nOptional variables:")
    for var, value in optional_vars.items():
        print(f"  ℹ️  {var}: {value}")
    
    print()
    return all_set


def main():
    """Run all tests"""
    print("\n" + "=" * 50)
    print("Account Setup Verification Script")
    print("=" * 50 + "\n")
    
    # Check environment
    env_ok = check_environment()
    
    if not env_ok:
        print("⚠️  Some environment variables are missing.")
        print("   Please set them before running tests.\n")
        sys.exit(1)
    
    # Run tests
    openai_ok = test_openai()
    gcp_ok = test_google_cloud()
    
    # Summary
    print("=" * 50)
    print("Summary")
    print("=" * 50)
    
    if openai_ok and gcp_ok:
        print("🎉 SUCCESS! All accounts are set up correctly!")
        print("\nYou're ready to start building the diet plan application!")
        return 0
    else:
        print("❌ Some tests failed. Please review the errors above.")
        print("\nRefer to ACCOUNT_SETUP_GUIDE.md for detailed setup instructions.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

