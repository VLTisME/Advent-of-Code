import torch
import torch.nn as nn
import math

class ScratchRNN(nn.Module):
    """
    A single-layer, unrolled Recurrent Neural Network implemented from scratch.
    It simulates a Many-to-One architecture for classification.
    """
    def __init__(self, input_size, hidden_size, output_size):
        super(ScratchRNN, self).__init__()
        self.hidden_size = hidden_size

        # --- Parameters for the Hidden State Update (Core RNN) ---
        
        # 1. Weights for the previous hidden state (h_{t-1})
        self.W_hh = nn.Parameter(torch.Tensor(hidden_size, hidden_size))
        
        # 2. Weights for the current input (x_t)
        self.W_xh = nn.Parameter(torch.Tensor(input_size, hidden_size))
        
        # 3. Bias for the hidden state
        self.b_h = nn.Parameter(torch.Tensor(hidden_size))
        
        # --- Parameters for the Final Output Layer ---
        # This maps the final hidden state to the class predictions
        self.W_hy = nn.Parameter(torch.Tensor(hidden_size, output_size))
        self.b_y = nn.Parameter(torch.Tensor(output_size))

        # Initialize weights and biases
        self.init_weights()

    def init_weights(self):
        """Initializes weights using a standard technique (Kaiming Uniform)."""
        stdv_hh = 1.0 / math.sqrt(self.hidden_size)
        stdv_xh = 1.0 / math.sqrt(self.hidden_size)
        
        nn.init.uniform_(self.W_hh, -stdv_hh, stdv_hh)
        nn.init.uniform_(self.W_xh, -stdv_xh, stdv_xh)
        
        # Biases are often initialized to zero
        nn.init.zeros_(self.b_h)
        nn.init.zeros_(self.W_hy)
        nn.init.zeros_(self.b_y)


    def forward(self, x):
        # x shape: (batch_size, seq_len, input_size)
        batch_size, seq_len, input_size = x.size()
        
        # --- 1. Initialize the Hidden State (h_0) ---
        # h_0 is typically a tensor of zeros, size (batch_size, hidden_size)
        h_t = torch.zeros(batch_size, self.hidden_size, device=x.device)
        
        # --- 2. Unroll the RNN Loop Over Time ---
        # We iterate through the sequence dimension (dim=1)
        for t in range(seq_len):
            # x_t shape: (batch_size, input_size)
            x_t = x[:, t, :] 
            
            # Matrix Multiplication: (Batch, Hidden) = (Batch, Input) @ (Input, Hidden) + (Batch, Hidden) @ (Hidden, Hidden) + (Hidden)
            # W_xh is transposed for the matrix multiplication (Input x Hidden)
            input_term = torch.matmul(x_t, self.W_xh) # x_t * W_xh
            hidden_term = torch.matmul(h_t, self.W_hh) # h_{t-1} * W_hh
            
            # Sum the terms and apply the non-linearity (tanh)
            h_t = torch.tanh(input_term + hidden_term + self.b_h)
            
            # The h_t tensor now holds the new hidden state h_t, which will be 
            # used as h_{t-1} in the next iteration. This is the **recurrence**!

        # --- 3. Compute Final Output ---
        # For sequence classification, we use the final hidden state (h_t after the loop)
        # Output shape: (batch_size, output_size)
        output = torch.matmul(h_t, self.W_hy) + self.b_y
        
        return output

# --- Example Usage and Verification ---

# Define the network dimensions
INPUT_SIZE = 5      # Features per time step
HIDDEN_SIZE = 10
OUTPUT_SIZE = 3     # Number of classes
SEQUENCE_LENGTH = 7
BATCH_SIZE = 4

# Create a synthetic batch of input data
# (Batch Size, Sequence Length, Input Features)
synthetic_input = torch.randn(BATCH_SIZE, SEQUENCE_LENGTH, INPUT_SIZE) 

# Instantiate the model
scratch_rnn = ScratchRNN(INPUT_SIZE, HIDDEN_SIZE, OUTPUT_SIZE)

# Perform a forward pass
output = scratch_rnn(synthetic_input)

print(f"Input Shape: {synthetic_input.shape}")
print(f"Output Shape (Logits): {output.shape}")
print(f"Final Hidden State (h_t) is implicitly size: ({BATCH_SIZE}, {HIDDEN_SIZE})")