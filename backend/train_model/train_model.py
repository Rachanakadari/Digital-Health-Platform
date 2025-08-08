# train_model.py
import numpy as np
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

# Dummy data: [age, weight]
X = np.array([
    [25, 60],
    [40, 85],
    [30, 70],
    [50, 95],
    [35, 65],
    [60, 100]
])

# Labels: 1 = high risk, 0 = low risk
y = np.array([0, 1, 0, 1, 0, 1])

# Build model
model = Sequential()
model.add(Dense(16, input_shape=(2,), activation='relu'))
model.add(Dense(8, activation='relu'))
model.add(Dense(1, activation='sigmoid'))

# Compile model
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])

# Train
model.fit(X, y, epochs=100, verbose=0)

# Save the model
model.save('../model/model.h5')


print("✅ Model trained and saved as model.h5")