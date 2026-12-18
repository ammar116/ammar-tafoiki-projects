import tensorflow as tf
import tensorflow_datasets as tfds


(ds_train, ds_test), ds_info = tfds.load('rock_paper_scissors', split=['train', 'test'], as_supervised=True, with_info=True)

def preprocess_grayscale(image, label):
    image = tf.image.resize(image, [124, 124])
    image = tf.image.rgb_to_grayscale(image)  # Converts (124, 124, 3) -> (124, 124, 1)
    image = tf.cast(image, tf.float32) / 255.0
    return image, label

ds_train = ds_train.map(preprocess_grayscale).cache().shuffle(2520).batch(128).prefetch(tf.data.AUTOTUNE)
ds_test = ds_test.map(preprocess_grayscale).batch(128).cache().prefetch(tf.data.AUTOTUNE)


model = tf.keras.models.Sequential([
    tf.keras.layers.Conv2D(32, (3, 3), activation='relu', input_shape=(124, 124, 1)),
    tf.keras.layers.MaxPooling2D((2, 2)),
    tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
    tf.keras.layers.MaxPooling2D((2, 2)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(64, activation='relu'),
    tf.keras.layers.Dense(3, activation='softmax')
])


model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])

model.summary()

model.fit(ds_train, epochs=10, validation_data=ds_test)

test_loss, test_acc = model.evaluate(ds_test)

print(test_acc)

model.save('rps_ai.keras')