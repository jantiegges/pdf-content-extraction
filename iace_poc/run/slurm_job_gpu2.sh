#!/bin/bash -x
#SBATCH --job-name=iace_vlocr_gpu2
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

PAR_PATH_TO_PROGRAM=run_app_jureca_gpu2.sh

chmod +x $PAR_PATH_TO_PROGRAM
srun --cpu_bind=v --accel-bind=gn $PAR_PATH_TO_PROGRAM
chmod -x $PAR_PATH_TO_PROGRAM