// managed by bakefile; edit only the parts marked "editable"
const types = ["feat", "fix", "chore", "docs", "style", "refactor", "perf", "test", "build", "ci", "revert"]

const types_glob = `{${types.join(",")}}`

// the angular preset's own pattern has no "!", so a "feat(scope)!:" header would parse with no type and release nothing
const parserOpts = { headerPattern: /^(\w*)(?:\((.*)\))?!?: (.*)$/ }

export default {
    branches: ["main"],
    plugins: [
        [
            "@semantic-release/commit-analyzer",
            {
                preset: "angular",
                parserOpts,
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
        ["@semantic-release/release-notes-generator", { preset: "angular", parserOpts }],
        "@semantic-release/github",
    ],
    // (editable) more options
}
