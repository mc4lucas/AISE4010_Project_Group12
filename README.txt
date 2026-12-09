AISE4010 Course Project - Group 12
Notebook: AISE4010_Project_Group12.ipynb

1. PROBLEM
Short-term multivariate highway traffic flow forecasting (5-minute-ahead prediction, horizon=1) across 170 sensors using a 1-hour historical lookback window (12 time steps) of traffic flow, average lane occupancy, and average vehicle speed. Benchmarks MLP, 1D-CNN, Vanilla RNN, LSTM, GRU, TCN, and Encoder-Only Transformer against a 24-hour Seasonal Naive Baseline using a chronological 60/20/20 train/val/test split and sensor-averaged MSE/RMSE.

2. DATASET & SOURCE
- Dataset: PEMS08 (Caltrans Performance Measurement System, District 8)
- Shape: (17856, 170, 3) float64 in PEMS08.npz (key: 'data')


3. SETUP
1. Create and activate a Python 3.10+ environment:
2. Install dependencies (All required dependencies can be executed through the notebook): pip install -r requirements.txt
3. (Optional) Install CUDA PyTorch support if running on GPU: pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu128

4. DATA PLACEMENT & DOWNLOAD
1. Download PEMS08.npz from https://www.kaggle.com/datasets/jvthunder/traffic-flow or from course project page.
2. Place the file in: ./src/PEMS08.npz


5. EXACT RUN ORDER
Open AISE4010_Project_Group12.ipynb and run all cells top-to-bottom (Kernel -> Restart Kernel and Run All Cells):
1. Environment Setup & Data Analysis (loads ./src/PEMS08.npz, validates data, generates EDA plots)
2. Chronological Splitting & StandardScaler Normalization (60% train / 20% val / 20% test)
3. 24-Hour Seasonal Naive Baseline
4. Unified PyTorch DataModule, Trainer & Grid Search Engine
5. (Optional) Checkpoint Loader (loads saved *_final.pth weights. Extract the zip file to the main path (Ensure all setup modules have been run, including the Transformer))
6. Sequential Model HPO & Training: MLP -> 1D-CNN -> Vanilla RNN -> LSTM -> GRU -> TCN -> Transformer
7. Final Benchmark Comparison & Post-Hoc Reliability Diagnostics

6. EXPECTED RUNTIME
- Full HPO + Training (all 7 models) on GPU: ~9 to 10 hours total
   * Lightweight models (MLP, 1D-CNN, LSTM, GRU): ~45 minutes each
   * Heavy models (Vanilla RNN, TCN, Time-Series Transformer): ~1.5-2 hours each
- CPU execution: Not recommended (significantly longer than GPU due to 78 HPO trials and 1.8M+ training windows)
- Evaluation only (using saved *_final.pth checkpoints): < 5 minutes

7. FINAL COMMIT
Final Commit Hash: [501f75648a29e9d78f0f43e453e45d354a5f1bc7]
