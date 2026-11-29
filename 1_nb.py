import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# 25 Legitimate Messages
legitimate_msgs = [
    "Hey, are we still meeting for lunch today at noon?",
    "Can you please pick up some milk and eggs on your way home?",
    "Your package is out for delivery and will arrive by 5 PM today.",
    "Let's catch up over coffee this weekend.",
    "Reminder: Dentist appointment tomorrow at 10:00 AM.",
    "Can you send me the notes from today's chemistry lecture?",
    "Happy Birthday! Hope you have a wonderful day celebrating.",
    "Your table reservation at the Italian restaurant is confirmed for 7 PM.",
    "Mom called, she wants you to call her back when you're free.",
    "Don't forget to submit your history project by Friday morning.",
    "Are you watching the game tonight?",
    "Can you email me the report when you finish it?",
    "Thanks for helping me move the furniture yesterday!",
    "Let's plan a hiking trip for next month.",
    "Your library books are due back in three days.",
    "Did you finish reading the book for our club meeting?",
    "I left my umbrella in your car, can I grab it later?",
    "See you at practice this afternoon at 4 PM.",
    "The meeting has been rescheduled to Thursday at 2 PM.",
    "Could you water the plants while I'm out of town?",
    "What time does the movie start tonight?",
    "Thanks for the great dinner recommendation!",
    "I'm running about ten minutes late, see you soon.",
    "Please let me know when you make it home safely.",
    "Can we reschedule our call to tomorrow morning?"
]

# 25 Fraud / Spam Messages
fraud_msgs = [
    "URGENT: Your bank account has been locked. Click here immediately to verify your details.",
    "Congratulations! You have been selected to win a free $1,000 gift card. Claim now!",
    "Security Alert: Unusual login attempt detected. Reset your password using this link.",
    "Your loan application of $50,000 has been pre-approved. Send your SSN to proceed.",
    "Claim your cash prize now by paying a small processing fee via cryptocurrency.",
    "ALERT: Your Netflix subscription has expired. Update your billing info here to avoid cancellation.",
    "You've won an iPhone 15 Pro! Click the link to pay shipping fees and claim your prize.",
    "Final Notice: IRS tax refund pending. Provide your details to claim $850 immediately.",
    "Win big at our online casino! Deposit $10 today and get a $500 bonus instantly.",
    "Your Apple ID has been locked due to suspicious activity. Verify your identity now.",
    "URGENT: Delivery failed for your parcel. Click the link to reschedule and pay a $2 fee.",
    "Your PayPal account has limited access. Confirm your credit card details immediately.",
    "Exclusive offer: Get a luxury watch for 90% off today only. Click to buy now!",
    "ALERT: Unauthorized transaction detected on your card. Call this number to secure funds.",
    "Congratulations winner! Text 'WIN' to 88888 to claim your brand new car.",
    "Your electricity will be disconnected today unless you pay your overdue bill via gift card.",
    "Work from home and earn $5,000 a week! Send us your bank details to get started.",
    "Investment opportunity: Double your Bitcoin in 24 hours guaranteed. Click here!",
    "Your Amazon account is suspended. Update your security questions via this web link.",
    "Free entry into our sweepstakes! Click the link to enter your personal details.",
    "Security warning: Virus detected on your phone. Download our cleaning app immediately.",
    "You have an unclaimed inheritance waiting for you. Reply with your full name and address.",
    "Low-interest debt consolidation approved! Click here to claim your funds instantly.",
    "Your tax return is ready for deposit. Enter your PIN and account number to collect.",
    "Flash sale: Claim your free designer handbag by covering a small delivery charge."
]

# Combine into a single DataFrame
messages = legitimate_msgs + fraud_msgs
labels = ['legitimate'] * len(legitimate_msgs) + ['fraud'] * len(fraud_msgs)

df = pd.DataFrame({
    'message': messages,
    'label': labels
})

# Convert labels to binary (0 for legitimate, 1 for fraud)
df['label_num'] = df['label'].map({'legitimate': 0, 'fraud': 1})

# Train-test split
X = df['message']
y = df['label_num']

vectorizer = CountVectorizer()
X_vectorized = vectorizer.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_vectorized, y, test_size=0.2, random_state=42)

# Train Naive Bayes model
model = MultinomialNB()
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)
print(f"Accuracy: {accuracy_score(y_test, predictions):.2f}")
print("\nClassification Report:")
print(classification_report(y_test, predictions, target_names=['legitimate', 'fraud']))

# --- PREDICT NEW UNSEEN MESSAGES ---

# 1. Create a list of new messages (including tricky edge cases)
new_messages = [
    "Hey, can we move our study session to 6 PM?",
    "URGENT: Your SBI KYC is pending. Click link to update immediately or account blocked.",
    "URGENT: Call me right now, I locked my keys inside the car!",
    "Congratulations! You won a free voucher worth Rs. 5000. Claim here.",
    "Your OTP for login is 482910. Do not share this with anyone."
]

# 2. Convert new messages to numbers using the SAME fitted vectorizer
new_messages_vectorized = vectorizer.transform(new_messages)

# 3. Predict labels (0 = legitimate, 1 = fraud) and confidence probabilities
new_predictions = model.predict(new_messages_vectorized)
probabilities = model.predict_proba(new_messages_vectorized)

# 4. Print the results clearly
print("\n--- New Message Predictions ---")
for msg, pred, prob in zip(new_messages, new_predictions, probabilities):
    label_text = "FRAUD" if pred == 1 else "LEGITIMATE"
    confidence = prob[pred] * 100
    print(f"Message: {msg}")
    print(f"Prediction: {label_text} (Confidence: {confidence:.1f}%)\n")