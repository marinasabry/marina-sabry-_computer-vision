# CNN from Scratch vs EfficientNetB0

Image classification on CIFAR-10 (10 classes, 60,000 images of 32x32).

## Models
- **CNN**: 3 convolutional blocks with BatchNorm and Dropout, trained from scratch.
- **EfficientNetB0**: pretrained on ImageNet, head training then fine-tuning of the last 30 layers.

## How to run
Open `cnn_vs_efficientnet.ipynb` in Google Colab, select a GPU runtime, and run all cells.

## Results
| Model | Test accuracy | Test loss | Params | Training time (min) | Inference (ms/image) |
|---|---|---|---|---|---|
| CNN | 86.05% | 0.408 | 306,154 | 8.7 | 0.26 |
| EfficientNetB0 | 91.92% | 0.241 | 4,062,381 | 15.4 | 1.41 |

## Conclusion
EfficientNetB0 is 5.87 points more accurate than the CNN trained from scratch.
The cost is about 13x more parameters, 1.8x longer training and 5.5x slower inference.
Cat was the hardest class for both models, mostly confused with dog.
