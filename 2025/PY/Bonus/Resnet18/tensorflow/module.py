import tensorflow as tf
from tensorflow.keras.layers import Conv2D, BatchNormalization, Activation, Add, Dense, MaxPool2D, GlobalAveragePooling2D

class BasicBlock_Keras(tf.keras.Model):
    expansion = 1

    def __init__(self, planes, stride=1):
        super(BasicBlock_Keras, self).__init__()
        self.planes = planes
        self.stride = stride

        # 1. Standard Convolution Block
        self.conv1 = Conv2D(planes, kernel_size=3, strides=stride, padding='same', use_bias=False)
        self.bn1 = BatchNormalization()
        
        self.conv2 = Conv2D(planes, kernel_size=3, strides=1, padding='same', use_bias=False)
        self.bn2 = BatchNormalization()

        # 2. Identity Shortcut / Downsample Block
        self.shortcut = lambda x: x # Default identity shortcut
        
    def build(self, input_shape):
        in_planes = input_shape[-1]
        
        # Check if the shortcut needs a projection (size or channel mismatch)
        if self.stride != 1 or in_planes != self.expansion * self.planes:
            self.shortcut = tf.keras.Sequential([
                Conv2D(self.expansion * self.planes, kernel_size=1, strides=self.stride, use_bias=False),
                BatchNormalization()
            ])
        super(BasicBlock_Keras, self).build(input_shape)

    def call(self, x):
        # Apply F(x)
        residual = x
        out = self.conv1(x)
        out = self.bn1(out)
        out = Activation('relu')(out)
        
        out = self.conv2(out)
        out = self.bn2(out)
        
        # Apply the Residual Connection: F(x) + x
        shortcut_out = self.shortcut(residual)
        out = Add()([out, shortcut_out]) # Add() performs the element-wise addition
        out = Activation('relu')(out)
        return out