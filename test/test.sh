#!/bin/bash
#SBATCH --job-name=nwchem_test
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=2G
#SBATCH --time=00:10:00
#SBATCH --output=test_%j.log

module load paraview/5.13.3 nwchem/7.3.1-py313-openmpi4-in5lzye
export OMP_NUM_THREADS=1

unset SLURM_CPU_BIND SLURM_CPU_BIND_LIST SLURM_CPU_BIND_TYPE
srun nwchem water.nw > water.out