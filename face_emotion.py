import cv2
import numpy as np
import streamlit as st

def detect_face_emotion(image=None, debug=False):
    """
    Fast face emotion detection using OpenCV cascade classifiers
    Analyzes facial features to determine emotion

    Args:
        image: Optional numpy array image. If None, captures from camera
        debug (bool): If True, returns detailed analysis information
    """
    try:
        # Load cascade classifiers
        face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        eyes_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_eye.xml'
        )
        smile_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_smile.xml'
        )
        
        # Get image from parameter or capture from camera
        if image is not None:
            frame = image
        else:
            # Capture frame from camera
            cap = cv2.VideoCapture(0)
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 480)  # Lower resolution for speed
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 360)

            ret, frame = cap.read()
            cap.release()

            if not ret:
                return "Calm" if not debug else {"emotion": "Calm", "error": "Could not capture from camera"}
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.2, 5, minSize=(100, 100))
        
        if len(faces) == 0:
            return "Calm"
        
        # Analyze the largest face
        face = max(faces, key=lambda f: f[2] * f[3])
        x, y, w, h = face
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        
        # Detect smiles
        smiles = smile_cascade.detectMultiScale(roi_gray, 1.8, 20, minSize=(25, 25))
        
        # Detect eyes
        eyes = eyes_cascade.detectMultiScale(roi_gray, 1.1, 4, minSize=(15, 15))
        
        # Analyze face region brightness and texture for emotion
        brightness = np.mean(roi_gray)

        # Get face aspect ratio (width/height)
        aspect_ratio = w / h if h > 0 else 1.0

        # Calculate face symmetry (rough measure)
        left_half = roi_gray[:, :w//2]
        right_half = roi_gray[:, w//2:]
        if left_half.shape[1] > 0 and right_half.shape[1] > 0:
            symmetry = np.mean(np.abs(left_half.mean(axis=1) - right_half.mean(axis=1)))
        else:
            symmetry = 0

        # Improved emotion detection logic
        smile_confidence = len(smiles)
        eye_confidence = len(eyes)

        # More sophisticated emotion classification
        if smile_confidence > 0 and eye_confidence >= 2:
            # Check if smile is genuine (with eye involvement)
            eye_regions = [roi_gray[ey:ey+eh, ex:ex+ew] for ex, ey, ew, eh in eyes[:2]]
            eye_brightness = np.mean([np.mean(eye_region) for eye_region in eye_regions]) if eye_regions else 100

            if eye_brightness < 80:  # Dark eyes with smile = genuine happiness
                return "Happy"
            else:
                # Smile but bright eyes might be forced or not genuine
                return "Calm" if brightness > 110 else "Sad"
        elif eye_confidence >= 2:
            # Analyze eye characteristics
            eyes_distances = [e[3] for e in eyes]  # Height of eye regions
            avg_eye_height = np.mean(eyes_distances) if eyes_distances else 0
            eye_positions = [e[1] for e in eyes]  # Y positions of eyes

            # Check for raised eyebrows (higher eye positions relative to face)
            avg_eye_y = np.mean(eye_positions) if eye_positions else h//2
            eyebrow_raised = avg_eye_y < h * 0.3  # Eyes high on face

            if avg_eye_height < 8:  # Very squinted eyes
                return "Stress"
            elif avg_eye_height > 20 and eyebrow_raised:  # Wide eyes, raised brows
                return "Sad"  # Surprise/sad expression
            elif brightness > 130 and symmetry < 15:  # Bright, symmetrical face
                return "Calm"
            elif brightness < 90:  # Dark face
                return "Sad"
            else:
                return "Calm"
        elif smile_confidence > 0:
            # Smile detected but no clear eyes - could be false positive
            # Check face symmetry and brightness
            if symmetry < 20 and brightness > 100:
                return "Happy"  # Symmetrical bright face with smile
            else:
                return "Calm"  # Asymmetric or dark face
        else:
            # No clear features detected
            if brightness > 120:
                emotion = "Calm"
            elif brightness < 80:
                emotion = "Sad"
            else:
                emotion = "Stress"

        # Return debug information if requested
        if debug:
            return {
                "emotion": emotion,
                "brightness": float(brightness),
                "smiles_detected": smile_confidence,
                "eyes_detected": eye_confidence,
                "symmetry": float(symmetry),
                "aspect_ratio": float(aspect_ratio),
                "faces_found": len(faces)
            }

        return emotion

    except Exception as e:
        print(f"Face detection error: {e}")
        if debug:
            return {"emotion": "Calm", "error": str(e)}
        return "Calm"