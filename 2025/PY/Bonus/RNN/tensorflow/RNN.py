import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import SimpleRNN, Dense, Embedding
import numpy as np

# 1. Hyperparameters & Data Setup (Conceptual)
VOCAB_SIZE = 1000 # Number of unique words/tokens
EMBEDDING_DIM = 10 # Input Features for the RNN
HIDDEN_SIZE = 64
OUTPUT_SIZE = 5
SEQUENCE_LENGTH = 20
BATCH_SIZE = 32

# Create synthetic data (for demonstration)
# Sequence data is often integer-encoded words, which are fed into an Embedding layer first
X_data = np.random.randint(1, VOCAB_SIZE, size=(100, SEQUENCE_LENGTH)) 
y_data = np.random.randint(0, OUTPUT_SIZE, size=(100, 1)) 

## 2. Model Definition
model = Sequential([
    # Input Layer: Converts integer tokens into dense vectors (the sequence features)
    tf.keras.layers.Embedding(
        input_dim=VOCAB_SIZE, 
        output_dim=EMBEDDING_DIM, 
        input_length=SEQUENCE_LENGTH
    ),
    
    # Core RNN Layer: 
    # By default, SimpleRNN returns only the output of the *last* time step, 
    # which is what we need for sequence classification (many-to-one).
    tf.keras.layers.SimpleRNN(HIDDEN_SIZE),
    
    # Output Layer: maps the hidden state to the final class prediction
    tf.keras.layers.Dense(OUTPUT_SIZE, activation='softmax')
])

# 3. Compile and Summary
model.compile(
    optimizer='adam', 
    loss='sparse_categorical_crossentropy', 
    metrics=['accuracy']
)

model.summary()