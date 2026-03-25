# Stress Alert System Demonstration
from mood_database import mood_db
from datetime import datetime, timedelta
import time

def demonstrate_stress_alerts():
    print("🚨 STRESS ALERT SYSTEM DEMONSTRATION")
    print("=" * 50)

    # Create a test user
    test_user_id = "demo_user_stress_test"

    print("📝 Simulating stress detection scenario...")
    print("User will report 'Stress' emotion multiple times to trigger alerts")
    print()

    # Simulate multiple stress detections
    stress_entries = [
        ("Stress", "text", 0.85),
        ("Stress", "face", 0.92),
        ("Stress", "speech", 0.78),
        ("Stress", "text", 0.88),  # This should trigger the alert (4th stress in 24h)
    ]

    for i, (emotion, input_type, confidence) in enumerate(stress_entries, 1):
        print(f"Entry {i}: {emotion} via {input_type} (confidence: {confidence})")

        # Store the mood entry (this will trigger stress alert check)
        mood_db.store_mood_entry(
            user_id=test_user_id,
            emotion=emotion,
            input_type=input_type,
            confidence=confidence,
            team_id="Engineering",
            department="Technology"
        )

        # Check for alerts after each entry
        alerts = mood_db.get_stress_alerts(test_user_id)
        if alerts:
            print(f"   🚨 ALERT TRIGGERED! Found {len(alerts)} stress alert(s)")
            for alert in alerts:
                timestamp, alert_type, severity, message = alert
                print(f"   📢 {alert_type} - {severity} severity")
                print(f"   💬 {message}")
        else:
            print("   ✅ No alerts yet")

        print()

    print("🎯 ALERT THRESHOLDS:")
    print("   • 2 stress detections in 24h = Low severity alert")
    print("   • 3 stress detections in 24h = Medium severity alert")
    print("   • 5+ stress detections in 24h = High severity alert")
    print()

    print("📊 FINAL STATUS:")
    total_alerts = len(mood_db.get_stress_alerts(test_user_id))
    print(f"   Total active alerts: {total_alerts}")

    if total_alerts > 0:
        print("   ✅ Stress alert system is working correctly!")
    else:
        print("   ⚠️  No alerts triggered (unexpected)")

if __name__ == "__main__":
    demonstrate_stress_alerts()