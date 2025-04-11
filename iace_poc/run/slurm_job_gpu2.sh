#!/bin/bash -x
#SBATCH --nodes=1
#SBATCH --cpus-per-task=8
#SBATCH --gpus-per-node=2
#SBATCH --ntasks-per-node=1
#SBATCH --threads-per-core=1

#SBATCH --time=3:00:00
#SBATCH --partition=dc-hwai
#SBATCH --account=westai0039

#SBATCH --output=/p/scratch/westai0039/dny/slurm/logs/mpi-out.%j
#SBATCH --error=/p/scratch/westai0039/dny/slurm/logs/mpi-err.%j

PAR_CONDA_ENV_NAME=iace
PAR_PATH_TO_PROGRAM=run_app_jureca_gpu2.sh

# Source conda environment
source ~/.bashrc
conda activate $PAR_CONDA_ENV_NAME

# IMPORTANT WORKAROUND FOR DC-HWAI PARTITION - not using RDMA, otherwise does not work
export NCCL_NET_GDR_LEVEL=0 # set to 0 for H100

echo "Starting job"

chmod +x $PAR_PATH_TO_PROGRAM
srun --cpu_bind=v --accel-bind=gn $PAR_PATH_TO_PROGRAM
chmod -x $PAR_PATH_TO_PROGRAM