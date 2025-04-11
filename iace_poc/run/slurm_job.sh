#!/bin/bash -x
#SBATCH --nodes=1
#SBATCH --cpus-per-task=16
#SBATCH --gpus-per-node=1
#SBATCH --ntasks-per-node=1
#SBATCH --threads-per-core=1

#SBATCH --time=24:00:00
#SBATCH --partition=dc-hwai
#SBATCH --account=westai0039

#SBATCH --output=/p/scratch/westai0039/dny/slurm/logs/mpi-out.%j
#SBATCH --error=/p/scratch/westai0039/dny/slurm/logs/mpi-err.%j

PAR_CONDA_ENV_NAME=iace
PAR_PATH_TO_PROGRAM=/asdf

# Source conda environment
source ~/.bashrc
conda activate $PAR_CONDA_ENV_NAME

# IMPORTANT WORKAROUND FOR DC-HWAI PARTITION - not using RDMA, otherwise does not work
export NCCL_NET_GDR_LEVEL=0 # set to 0 for H100

echo "Starting script"
# srun --cpu_bind=v --accel-bind=gn \
#     python -u src/open_clip_train/main.py \
#     --save-frequency 1 \
#     --report-to tensorboard

# chmod +x my_program.sh
srun --cpu_bind=v --accel-bind=gn $PAR_PATH_TO_PROGRAM
