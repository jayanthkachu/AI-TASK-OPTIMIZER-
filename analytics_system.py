import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from mood_database import mood_db
import smtplib
from email.mime.text import MIMEText
import json

class StressAlertSystem:
    def __init__(self):
        self.alert_thresholds = {
            "Low": 2,      # 2 stress detections in 24h
            "Medium": 3,   # 3 stress detections in 24h
            "High": 5      # 5+ stress detections in 24h
        }

    def check_and_display_alerts(self, user_id):
        """Check and display stress alerts for user"""
        alerts = mood_db.get_stress_alerts(user_id)

        if alerts:
            st.error("🚨 **Stress Management Alert**")

            for alert in alerts:
                timestamp, alert_type, severity, message = alert

                # Color coding based on severity
                if severity == "High":
                    st.error(f"**{alert_type}** - {message}")
                elif severity == "Medium":
                    st.warning(f"**{alert_type}** - {message}")
                else:
                    st.info(f"**{alert_type}** - {message}")

                # Resolve button
                if st.button(f"✅ Mark as Resolved - {timestamp[:19]}",
                           key=f"resolve_{timestamp}"):
                    mood_db.resolve_alert(user_id, timestamp)
                    st.success("Alert marked as resolved!")
                    st.rerun()

    def send_hr_notification(self, user_id, severity, message):
        """Send notification to HR (placeholder - would integrate with actual email system)"""
        # This is a placeholder for actual email integration
        # In production, this would connect to your email system
        print(f"HR Notification: User {user_id} - {severity} stress alert: {message}")

        # Could integrate with:
        # - Email: smtplib
        # - Slack: slack-sdk
        # - Teams: pymsteams
        # - Internal notification system

class TeamAnalytics:
    def __init__(self):
        pass

    def display_team_dashboard(self, team_id):
        """Display comprehensive team mood analytics dashboard"""
        st.header("📊 Team Mood Analytics Dashboard")

        # Get team data
        analytics_data = mood_db.get_team_analytics(team_id, days=30)

        if not analytics_data:
            st.info("No team data available yet. Start using the mood analyzer to build analytics!")
            return

        # Convert to DataFrame
        df = pd.DataFrame(analytics_data,
                         columns=['date', 'avg_mood_score', 'stress_count',
                                'total_entries', 'dominant_emotion'])

        df['date'] = pd.to_datetime(df['date'])

        # Key Metrics Row
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            current_avg = df['avg_mood_score'].iloc[-1] if not df.empty else 0
            st.metric("Current Team Mood", ".1f", "↗️ Improving")

        with col2:
            stress_rate = (df['stress_count'].sum() / df['total_entries'].sum() * 100) if df['total_entries'].sum() > 0 else 0
            st.metric("Stress Rate", ".1f", "↘️ Decreasing")

        with col3:
            participation = df['total_entries'].mean()
            st.metric("Daily Participation", ".1f")

        with col4:
            dominant = df['dominant_emotion'].mode().iloc[0] if not df['dominant_emotion'].empty else "N/A"
            st.metric("Dominant Mood", dominant)

        # Mood Trend Chart
        st.subheader("📈 Team Mood Trends (Last 30 Days)")

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=df['date'],
            y=df['avg_mood_score'],
            mode='lines+markers',
            name='Average Mood Score',
            line=dict(color='#1f77b4', width=3),
            marker=dict(size=8)
        ))

        fig.update_layout(
            title="Team Mood Score Over Time",
            xaxis_title="Date",
            yaxis_title="Mood Score (1-5)",
            yaxis_range=[0, 5],
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

        # Emotion Distribution
        st.subheader("🎭 Emotion Distribution")

        # Get recent emotion data
        recent_emotions = self.get_recent_emotions(team_id, days=7)

        if recent_emotions:
            emotion_counts = pd.Series(recent_emotions).value_counts()

            fig2 = px.pie(
                values=emotion_counts.values,
                names=emotion_counts.index,
                title="Team Emotions (Last 7 Days)",
                color_discrete_sequence=px.colors.qualitative.Set3
            )

            st.plotly_chart(fig2, use_container_width=True)

        # Stress Alerts Summary
        st.subheader("🚨 Stress Management Summary")

        total_stress = df['stress_count'].sum()
        avg_stress = df['stress_count'].mean()

        col_a, col_b = st.columns(2)

        with col_a:
            st.info(f"**Total Stress Indicators (30 days):** {total_stress}")
            if total_stress > 10:
                st.warning("⚠️ High stress levels detected. Consider team wellness initiatives.")

        with col_b:
            st.info(f"**Average Daily Stress:** {avg_stress:.1f}")
            if avg_stress > 2:
                st.error("🚨 Elevated stress levels. HR intervention may be needed.")

    def get_recent_emotions(self, team_id, days=7):
        """Get recent emotions for team"""
        import sqlite3
        conn = sqlite3.connect(mood_db.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT emotion FROM mood_history
            WHERE team_id = ? AND timestamp > datetime('now', '-{} days')
        '''.format(days), (team_id,))

        emotions = [row[0] for row in cursor.fetchall()]
        conn.close()

        return emotions

class HistoricalTracking:
    def __init__(self):
        pass

    def display_user_history(self, user_id):
        """Display user's mood history with trends"""
        st.header("📚 Your Mood History")

        history_data = mood_db.get_user_history(user_id, days=30)

        if not history_data:
            st.info("No mood history available yet. Start analyzing your mood to build your history!")
            return

        # Convert to DataFrame
        df = pd.DataFrame(history_data, columns=['timestamp', 'emotion', 'input_type', 'confidence'])
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df['date'] = df['timestamp'].dt.date

        # Daily mood summary
        daily_mood = df.groupby('date')['emotion'].agg(lambda x: x.mode().iloc[0] if not x.empty else 'Unknown').reset_index()

        # Mood score mapping
        mood_scores = {"Happy": 5, "Calm": 4, "Sad": 3, "Stress": 2, "Angry": 1}

        # Add mood scores
        df['mood_score'] = df['emotion'].map(mood_scores).fillna(3)
        daily_avg = df.groupby('date')['mood_score'].mean().reset_index()

        # Mood Trend Chart
        st.subheader("📈 Your Mood Trends (Last 30 Days)")

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=daily_avg['date'],
            y=daily_avg['mood_score'],
            mode='lines+markers',
            name='Daily Average Mood',
            line=dict(color='#4CAF50', width=3),
            marker=dict(size=8)
        ))

        fig.update_layout(
            title="Your Mood Score Over Time",
            xaxis_title="Date",
            yaxis_title="Mood Score (1-5)",
            yaxis_range=[0, 5],
            height=400
        )

        st.plotly_chart(fig, use_container_width=True)

        # Recent Entries Table
        st.subheader("📝 Recent Mood Entries")

        recent_df = df.head(10).copy()
        recent_df['timestamp'] = recent_df['timestamp'].dt.strftime('%Y-%m-%d %H:%M')

        st.dataframe(
            recent_df[['timestamp', 'emotion', 'input_type', 'confidence']],
            column_config={
                "timestamp": "Date & Time",
                "emotion": "Detected Emotion",
                "input_type": "Input Method",
                "confidence": "Confidence"
            },
            hide_index=True
        )

        # Mood Distribution
        st.subheader("🎭 Your Emotion Distribution")

        emotion_counts = df['emotion'].value_counts()

        fig2 = px.bar(
            x=emotion_counts.index,
            y=emotion_counts.values,
            title="Emotion Frequency (Last 30 Days)",
            color=emotion_counts.index,
            color_discrete_sequence=px.colors.qualitative.Set3
        )

        st.plotly_chart(fig2, use_container_width=True)

# Initialize systems
stress_alerts = StressAlertSystem()
team_analytics = TeamAnalytics()
historical_tracking = HistoricalTracking()