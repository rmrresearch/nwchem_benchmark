#!/bin/bash
#SBATCH --job-name=8_128_b3lyp_tz_decane
#SBATCH --nodes=8
#SBATCH --ntasks=8
#SBATCH --cpus-per-task=128
#SBATCH --hint=nomultithread
#SBATCH --mem=0
#SBATCH --exclusive
#SBATCH --constraint=zen5
#SBATCH --exclude=nova25-[1-15],nova25-gpu-[1-4],nova26-gpu-[1-2]
#SBATCH --time=06:00:00
#SBATCH --mail-type=END,FAIL
#SBATCH --mail-user=jl13@iastate.edu

module load paraview/5.13.3 nwchem/7.3.1-py313-openmpi4-in5lzye
export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK

cd alkane_benchmark
mkdir -p $SLURM_JOB_ID
cd $SLURM_JOB_ID
ln -sfn $TMPDIR ./scratch
unset SLURM_CPU_BIND SLURM_CPU_BIND_LIST SLURM_CPU_BIND_TYPE
python ../run_nwchem.py 8_128_b3lyp_tz_decane.txt
