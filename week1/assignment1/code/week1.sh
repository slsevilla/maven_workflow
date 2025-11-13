# This script is used to set up the environment for the Agentic AI course and run the assistant app.
part=$1

# Move to your project directory that you setup last week - 
agentic_dir="/home/ubuntu/agentic_ai"

# In addition to the packages you installed in first week, we'll install another package. Run the below command to make sure everything is setup correctly before you begin.
if [[ $part == "setup" ]]; then
    # Change to the agentic_ai directory
    cd $agentic_dir/code

    # Activate your python setup for the course
    echo "Setting up the environment for Agentic AI course..."
    bash source.sh
else
    # For running the assistant app with part 1-3 solution
    #python run.py --mode {part2, part3}
    python run.py --mode $part
fi
