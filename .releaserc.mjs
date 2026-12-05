// managed by bakefile; edit only the parts marked "editable"
const types = ["feat", "fix", "chore", "docs", "style", "refactor", "perf", "test", "build", "ci", "revert"]

const types_glob = `{${types.join(",")}}`

export default {
    branches: ["main"],
    plugins: [
        [
            "@semantic-release/commit-analyzer",
            {
                preset: "angular",
                releaseRules: [
                    {
                        type: types_glob,
                        subject: "*\\[MAJOR\\]*",
                        release: "major",
                    },
                    {
                        type: types_glob,
                        subject: "*\\[MINOR\\]*",
                        release: "minor",
                    },
                    {
                        type: types_glob,
                        release: "patch",
                    },
                ],
            },
        ],
        "@semantic-release/release-notes-generator",
        "@semantic-release/github",
    ],
    // (editable) more options
}
