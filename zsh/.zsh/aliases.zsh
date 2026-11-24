alias e="exit"
alias v="nvim"
alias tmux="tmux -f ~/.config/tmux/tmux.conf"
alias t="tmux"
alias lgit="lazygit --use-config-dir ~/.config/lazygit/"
alias ldoc="lazydocker"
alias tldr='tldr -c'
# Session logging is a Claude Code `Stop` hook now (~/.agents/hooks/log-session.sh),
# not a launch wrapper — it runs no matter how claude starts (incl. the tmux
# resurrect plugin's bare `claude --resume`), so these call the claude binary directly.
#
# Naming: cc + [d = --dangerously-skip-permissions] + [p = personal | m = moatlab]
# + [moatlab account number]. There is no un-numbered ccm: there is no picker,
# so every moatlab launch names its account explicitly. There is deliberately NO letter for the permission mode: auto mode comes from
# settings.json ("permissions": {"defaultMode": "auto"}), never from the alias,
# and as of 2026-08-14 it is Claude Code's own default for Pro/Max/Team anyway.
# The old `n` in ccn/ccnm encoded neither -- it documented a setting that lives
# somewhere else -- so it was dropped; `d` stays because it IS a real flag here.
#
# Personal account. `env -u` REMOVES CLAUDE_CONFIG_DIR rather than leaving it to
# chance: bare `claude` silently picks up an inherited CLAUDE_CONFIG_DIR, and the
# tmux server's global environment is inherited from whatever started it -- so a
# server first spawned from inside a moatlab session (e.g. an agent running
# `tmux new-session` when no server was up) makes every pane's `ccp` open the
# business account.
# Do NOT "fix" this by pinning CLAUDE_CONFIG_DIR=$HOME/.claude instead: the
# default profile's config/state file is the home-root ~/.claude.json, but
# setting the var moves that lookup to $CLAUDE_CONFIG_DIR/.claude.json
# (~/.claude/.claude.json), which is empty -> claude sees a fresh install and
# prompts for login. Only the *absence* of the var reproduces default behavior.
alias ccp='env -u CLAUDE_CONFIG_DIR claude'
alias ccdp='env -u CLAUDE_CONFIG_DIR claude --dangerously-skip-permissions'
# Business (moatlab) accounts, one profile per login: account 1 is ~/.claude-moatlab,
# account N>1 is ~/.claude-moatlabN. Each CLAUDE_CONFIG_DIR isolates creds/settings;
# which account a profile is logged into is decided by /login, not by anything here.
# bootstrap.sh symlinks every profile's projects/ + my-session-logs/ into ~/.claude,
# so `ccm2 --resume <id>` also finds sessions started under ccp or ccm1.
# `claude` is a real command (not an alias), so it IS reached after the env-var assignment.
alias ccm1='CLAUDE_CONFIG_DIR=$HOME/.claude-moatlab claude'
alias ccdm1='CLAUDE_CONFIG_DIR=$HOME/.claude-moatlab claude --dangerously-skip-permissions'
alias ccm2='CLAUDE_CONFIG_DIR=$HOME/.claude-moatlab2 claude'
alias ccdm2='CLAUDE_CONFIG_DIR=$HOME/.claude-moatlab2 claude --dangerously-skip-permissions'
alias cxn='~/.local/scripts-private/codex-with-untracked-state'
alias cxd='~/.local/scripts-private/codex-with-untracked-state --dangerously-bypass-approvals-and-sandbox'
alias ocn='~/.local/scripts-private/opencode-with-session-logging'

alias dotfiles="cd ~/dotfiles/; nvim .; cd - > /dev/null"
alias scp="scp -p"

function y() {
    local tmp="$(mktemp -t "yazi-cwd.XXXXXX")" cwd
    yazi "$@" --cwd-file="$tmp"
    if cwd="$(command cat -- "$tmp")" && [ -n "$cwd" ] && [ "$cwd" != "$PWD" ]; then
        builtin cd -- "$cwd"
    fi
    rm -f -- "$tmp"
}

if [[ "$(uname)" == "Darwin" ]]; then
    psa() { ps -eo lstart,user,pid,%cpu,%mem,stat,command | tail -n +2 | sort -k5,5n -k2,2M -k3,3n -k4,4 | grcat conf.ps; }
else
    psa() { ps aux --sort=start_time | grep -v ' \[.*\]$' | grcat conf.ps; }
fi

if [[ -e ~/.cargo/bin/eza ]]; then
    # Functions, not aliases: eza reads the paths to list from stdin when stdin is
    # not a terminal and no path is given, so a bare `ls` blocks forever in shells
    # whose stdin never closes (coding agents). Fall back to the real ls there.
    # The unalias keeps a re-source from expanding an old alias in the definitions.
    unalias ls ll la lla 2>/dev/null
    function ls { if [[ -t 0 ]]; then eza "$@"; else command ls "$@"; fi }
    function ll { if [[ -t 0 ]]; then eza -l "$@"; else command ls -l "$@"; fi }
    function la { if [[ -t 0 ]]; then eza -a "$@"; else command ls -a "$@"; fi }
    function lla { if [[ -t 0 ]]; then eza -la "$@"; else command ls -la "$@"; fi }
else
    alias ll="ls -l"
    alias la="ls -a"
    alias lla="ls -la"
fi

if [[ -e ~/.cargo/bin/bat ]]; then
    alias less="bat --paging=always"
    alias cat="bat -pp"
fi

# Table viewers: csvlens for CSV/TSV, markdown-reader (crate
# markdown-tui-explorer) for markdown, where Enter opens a table at full width.
if [[ -e ~/.cargo/bin/csvlens ]]; then
    alias csv="csvlens"
fi

if [[ -e ~/.cargo/bin/markdown-reader ]]; then
    alias mdr="markdown-reader"
fi

# View a table file with the viewer that fits its type.
function tv {
    case "$1" in
        *.tsv) csvlens -t "$@" ;;
        *.csv) csvlens "$@" ;;
        *.md)  markdown-reader "$@" ;;
        *)     echo "tv: no viewer for $1" >&2; return 1 ;;
    esac
}

if [[ -e ~/.cargo/bin/zoxide ]] && [[ $- == *i* ]]; then
    eval "$(zoxide init zsh)"
    alias cd=z
fi

# --- Ask Claude from shell ---
alias '??'='~/.local/scripts-private/ask-claude'
