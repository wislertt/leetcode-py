# sourced by prepare and cleanup

# sets repo, run, marker and pointer, or exits before anything is deleted
resolve_run_folder() {
    local path=$1 recorded entries
    [[ $path == /* ]] || path=$PWD/$path
    repo=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
    pointer=$(git -C "$repo" rev-parse --absolute-git-dir)/verify-leetcode-py.sh
    run=$(cd "$path" && pwd -P)
    marker=$run/.verify-leetcode-py-run
    if [[ $run/ == "$repo"/* || $repo/ == "$run"/* ]]; then
        refuse "$run and the checkout $repo must not contain each other"
    fi
    if [[ -f $marker ]]; then
        recorded=$(cat "$marker")
        [[ $recorded == "$run" ]] || refuse "$marker names another folder, $recorded"
    else
        entries=$(ls -A "$run")
        [[ -z $entries ]] || refuse "$run is not empty and prepare did not make it"
    fi
}

refuse() {
    echo "$(basename "$0"): $1" >&2
    exit 1
}
