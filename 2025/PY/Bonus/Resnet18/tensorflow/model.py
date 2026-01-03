from module import *

def make_layer_keras(block, planes, num_blocks, stride, input_tensor):
    """Creates a sequence of residual blocks using Keras functional API."""
    strides = [stride] + [1] * (num_blocks - 1)
    x = input_tensor
    for stride in strides:
        x = block(planes, stride)(x)
    return x

def ResNet18_Keras(input_shape=(224, 224, 3), num_classes=10):
    input_tensor = tf.keras.Input(shape=input_shape)
    
    # Initial 7x7 Conv and MaxPool
    x = Conv2D(64, kernel_size=7, strides=2, padding='same', use_bias=False)(input_tensor)
    x = BatchNormalization()(x)
    x = Activation('relu')(x)
    x = MaxPool2D(pool_size=3, strides=2, padding='same')(x)
    
    # Residual Layers (Stages 1-4)
    # Layer 1: 64 channels, 2 blocks, stride 1
    x = make_layer_keras(BasicBlock_Keras, 64, 2, 1, x)
    # Layer 2: 128 channels, 2 blocks, stride 2 (downsampling)
    x = make_layer_keras(BasicBlock_Keras, 128, 2, 2, x)
    # Layer 3: 256 channels, 2 blocks, stride 2
    x = make_layer_keras(BasicBlock_Keras, 256, 2, 2, x)
    # Layer 4: 512 channels, 2 blocks, stride 2
    x = make_layer_keras(BasicBlock_Keras, 512, 2, 2, x)
    
    # Final Classification Head
    x = GlobalAveragePooling2D()(x)
    x = Dense(num_classes, activation='softmax')(x)
    
    model = tf.keras.Model(inputs=input_tensor, outputs=x, name='resnet18')
    return model

# Example Usage
# model_keras = ResNet18_Keras(input_shape=(224, 224, 3), num_classes=1000)
# model_keras.summary()