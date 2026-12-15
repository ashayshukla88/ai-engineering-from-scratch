import torch
import time

size = 5000
a_cpu = torch.randn(size, size)
b_cpu = torch.randn(size, size)

a_gpu = a_cpu.to("cuda").half()
b_gpu = b_cpu.to("cuda").half()

for i in range(5):
    torch.cuda.synchronize()
    start = time.time()
    c_gpu = a_gpu @ b_gpu
    torch.cuda.synchronize()
    gpu_time = time.time() - start
    print(f"GPU run {i + 1}: {gpu_time:.4f}s")