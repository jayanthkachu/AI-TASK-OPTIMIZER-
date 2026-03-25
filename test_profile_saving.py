# Test User Profile Saving Functionality
from mood_database import mood_db

def test_profile_saving():
    print("🧪 Testing User Profile Saving Functionality")
    print("=" * 50)

    # Test user ID
    test_user_id = "demo_user_001"

    # Test 1: Save a new profile
    print("Test 1: Saving new user profile...")
    mood_db.save_user_profile(
        user_id=test_user_id,
        user_name="John Doe",
        team_id="Engineering",
        department="Technology"
    )
    print("✅ Profile saved successfully!")

    # Test 2: Retrieve the profile
    print("\nTest 2: Retrieving saved profile...")
    profile = mood_db.get_user_profile(test_user_id)
    if profile:
        print(f"✅ Profile loaded: {profile}")
        assert profile['user_name'] == "John Doe"
        assert profile['team_id'] == "Engineering"
        assert profile['department'] == "Technology"
        print("✅ All profile data matches!")
    else:
        print("❌ Failed to load profile")
        return False

    # Test 3: Update the profile
    print("\nTest 3: Updating profile...")
    mood_db.save_user_profile(
        user_id=test_user_id,
        user_name="John Smith",
        team_id="Marketing",
        department="Business"
    )
    print("✅ Profile updated successfully!")

    # Test 4: Verify the update
    print("\nTest 4: Verifying profile update...")
    updated_profile = mood_db.get_user_profile(test_user_id)
    if updated_profile:
        print(f"✅ Updated profile: {updated_profile}")
        assert updated_profile['user_name'] == "John Smith"
        assert updated_profile['team_id'] == "Marketing"
        assert updated_profile['department'] == "Business"
        print("✅ Profile update verified!")
    else:
        print("❌ Failed to load updated profile")
        return False

    print("\n🎉 All tests passed! User profile saving is working correctly.")
    return True

if __name__ == "__main__":
    test_profile_saving()