import torch
import torch.nn as nn

# Function to calculate output size after convolution/pooling (Optional, for reference)
def conv_output_size(input_size, kernel_size, stride, padding):
    return (input_size - kernel_size + 2 * padding) // stride + 1

class BasicBlock(nn.Module):
    # ResNet-18/34 use the BasicBlock (two 3x3 convolutions)
    expansion = 1

    def __init__(self, in_planes, planes, stride=1):
        super(BasicBlock, self).__init__()
        
        # 1. Standard Convolution Block
        self.conv1 = nn.Conv2d(in_planes, planes, kernel_size=3, stride=stride, padding=1, bias=False)
        self.bn1 = nn.BatchNorm2d(planes)
        
        self.conv2 = nn.Conv2d(planes, planes, kernel_size=3, stride=1, padding=1, bias=False)
        self.bn2 = nn.BatchNorm2d(planes)

        # 2. Identity Shortcut / Downsample Block
        self.shortcut = nn.Sequential()
        if stride != 1 or in_planes != self.expansion * planes:
            # If input size or channel count needs to change, use a 1x1 convolution
            self.shortcut = nn.Sequential(
                nn.Conv2d(in_planes, self.expansion * planes, kernel_size=1, stride=stride, bias=False),
                nn.BatchNorm2d(self.expansion * planes)
            )

    def forward(self, x):
        # Apply F(x)
        out = nn.ReLU()(self.bn1(self.conv1(x)))
        out = self.bn2(self.conv2(out))
        
        # Apply the Residual Connection: F(x) + x
        out += self.shortcut(x)
        out = nn.ReLU()(out)
        return out