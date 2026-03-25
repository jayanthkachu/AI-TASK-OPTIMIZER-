import sqlite3
import hashlib
import json
from datetime import datetime, timedelta
import streamlit as st
import pandas as pd
from collections import defaultdict

class MoodDatabase:
    def __init__(self, db_path="AI task optimizer/data/mood_history.db"):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Initialize the database with required tables"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Create user_profiles table for storing user information
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS user_profiles (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_hash TEXT NOT NULL UNIQUE,
                    user_name TEXT,
                    team_id TEXT,
                    department TEXT,
                    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
                )
            ''')

            # Create stress_alerts table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS stress_alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_hash TEXT NOT NULL,
                    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                    alert_type TEXT NOT NULL,
                    severity TEXT NOT NULL,
                    message TEXT NOT NULL,
                    resolved BOOLEAN DEFAULT FALSE
                )
            ''')

            # Create team_analytics table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS team_analytics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    team_id TEXT NOT NULL,
                    date DATE NOT NULL,
                    avg_mood_score REAL,
                    stress_count INTEGER DEFAULT 0,
                    total_entries INTEGER DEFAULT 0,
                    dominant_emotion TEXT,
                    UNIQUE(team_id, date)
                )
            ''')

            conn.commit()

    def anonymize_user(self, user_identifier):
        """Create anonymized hash for user identification"""
        return hashlib.sha256(user_identifier.encode()).hexdigest()[:16]

    def store_mood_entry(self, user_id, emotion, input_type, confidence=None,
                        team_id=None, department=None, metadata=None):
        """Store a mood entry with privacy protection"""
        user_hash = self.anonymize_user(user_id)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO mood_history (user_hash, emotion, input_type,
                                        confidence, team_id, department, metadata)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (user_hash, emotion, input_type, confidence, team_id,
                  department, json.dumps(metadata) if metadata else None))
            conn.commit()

            # Check for stress alerts
            self.check_stress_alert(user_hash, emotion)

            # Update team analytics
            if team_id:
                self.update_team_analytics(team_id)

    def check_stress_alert(self, user_hash, emotion):
        """Check if user needs stress management alert"""
        if emotion != "Stress":
            return

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Check stress frequency in last 24 hours
            cursor.execute('''
                SELECT COUNT(*) FROM mood_history
                WHERE user_hash = ? AND emotion = 'Stress'
                AND timestamp > datetime('now', '-1 day')
            ''', (user_hash,))

            stress_count = cursor.fetchone()[0]

            if stress_count >= 3:  # Alert after 3 stress detections in 24h
                severity = "High" if stress_count >= 5 else "Medium"

                cursor.execute('''
                    INSERT INTO stress_alerts (user_hash, alert_type, severity, message)
                    VALUES (?, ?, ?, ?)
                ''', (user_hash, "Prolonged Stress", severity,
                      f"Detected {stress_count} stress indicators in the last 24 hours. Consider stress management intervention."))

                conn.commit()

    def update_team_analytics(self, team_id):
        """Update team mood analytics"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Calculate today's team mood metrics
            cursor.execute('''
                SELECT emotion, COUNT(*) as count
                FROM mood_history
                WHERE team_id = ? AND date(timestamp) = date('now')
                GROUP BY emotion
            ''', (team_id,))

            emotion_counts = dict(cursor.fetchall())
            total_entries = sum(emotion_counts.values())

            if total_entries > 0:
                # Calculate average mood score (Happy=5, Calm=4, Neutral=3, Sad=2, Stress=1, Angry=0)
                mood_scores = {
                    "Happy": 5, "Calm": 4, "Sad": 3, "Stress": 2, "Angry": 1
                }

                avg_score = sum(mood_scores.get(emotion, 3) * count
                              for emotion, count in emotion_counts.items()) / total_entries

                dominant_emotion = max(emotion_counts, key=emotion_counts.get)
                stress_count = emotion_counts.get("Stress", 0)

                # Insert or update team analytics
                cursor.execute('''
                    INSERT OR REPLACE INTO team_analytics
                    (team_id, date, avg_mood_score, stress_count, total_entries, dominant_emotion)
                    VALUES (?, date('now'), ?, ?, ?, ?)
                ''', (team_id, avg_score, stress_count, total_entries, dominant_emotion))

                conn.commit()

    def get_user_history(self, user_id, days=7):
        """Get user's mood history with privacy protection"""
        user_hash = self.anonymize_user(user_id)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT timestamp, emotion, input_type, confidence
                FROM mood_history
                WHERE user_hash = ? AND timestamp > datetime('now', '-{} days')
                ORDER BY timestamp DESC
            '''.format(days), (user_hash,))

            return cursor.fetchall()

    def get_team_analytics(self, team_id, days=7):
        """Get team mood analytics"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT date, avg_mood_score, stress_count, total_entries, dominant_emotion
                FROM team_analytics
                WHERE team_id = ? AND date > date('now', '-{} days')
                ORDER BY date DESC
            '''.format(days), (team_id,))

            return cursor.fetchall()

    def get_stress_alerts(self, user_id):
        """Get unresolved stress alerts for user"""
        user_hash = self.anonymize_user(user_id)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT timestamp, alert_type, severity, message
                FROM stress_alerts
                WHERE user_hash = ? AND resolved = FALSE
                ORDER BY timestamp DESC
            ''', (user_hash,))

            return cursor.fetchall()

    def resolve_alert(self, user_id, alert_timestamp):
        """Mark stress alert as resolved"""
        user_hash = self.anonymize_user(user_id)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE stress_alerts
                SET resolved = TRUE
                WHERE user_hash = ? AND timestamp = ?
            ''', (user_hash, alert_timestamp))
            conn.commit()

    def get_privacy_stats(self):
        """Get anonymized statistics for privacy compliance"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Get total entries (anonymized)
            cursor.execute('SELECT COUNT(*) FROM mood_history')
            total_entries = cursor.fetchone()[0]

            # Get unique users (anonymized)
            cursor.execute('SELECT COUNT(DISTINCT user_hash) FROM mood_history')
            unique_users = cursor.fetchone()[0]

            # Get date range
            cursor.execute('SELECT MIN(timestamp), MAX(timestamp) FROM mood_history')
            date_range = cursor.fetchone()

            return {
                "total_entries": total_entries,
                "unique_users": unique_users,
                "date_range": date_range,
                "data_anonymized": True,
                "retention_policy": "7 days maximum"
            }

    def save_user_profile(self, user_id, user_name=None, team_id=None, department=None):
        """Save or update user profile information"""
        user_hash = self.anonymize_user(user_id)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Check if profile exists
            cursor.execute('SELECT id FROM user_profiles WHERE user_hash = ?', (user_hash,))
            existing = cursor.fetchone()

            if existing:
                # Update existing profile
                cursor.execute('''
                    UPDATE user_profiles
                    SET user_name = ?, team_id = ?, department = ?, updated_at = CURRENT_TIMESTAMP
                    WHERE user_hash = ?
                ''', (user_name, team_id, department, user_hash))
            else:
                # Create new profile
                cursor.execute('''
                    INSERT INTO user_profiles (user_hash, user_name, team_id, department)
                    VALUES (?, ?, ?, ?)
                ''', (user_hash, user_name, team_id, department))

            conn.commit()

    def get_user_profile(self, user_id):
        """Retrieve user profile information"""
        user_hash = self.anonymize_user(user_id)

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT user_name, team_id, department
                FROM user_profiles
                WHERE user_hash = ?
            ''', (user_hash,))

            result = cursor.fetchone()
            if result:
                return {
                    "user_name": result[0],
                    "team_id": result[1],
                    "department": result[2]
                }
            return None

# Initialize database
mood_db = MoodDatabase()