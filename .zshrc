# Path to your oh-my-zsh installation.
export ZSH="$HOME/.oh-my-zsh"

# Set name of the theme to load --- if set to "random", it will
# load a random theme each time oh-my-zsh is loaded, in which case,
# to know which specific one was loaded, run: echo $RANDOM_THEME
# See https://github.com/ohmyzsh/ohmyzsh/wiki/Themes
ZSH_THEME="agnoster"

# Set list of themes to pick from when loading at random
# Setting this variable when ZSH_THEME=random will cause zsh to load
# a theme from this variable instead of looking in $ZSH/themes/
# If set to an empty array, this variable will have no effect.
# ZSH_THEME_RANDOM_CANDIDATES=( "robbyrussell" "agnoster" )

# Uncomment the following line to use case-sensitive completion.
# CASE_SENSITIVE="true"

# Uncomment the following line to use hyphen-insensitive completion.
# Case-sensitive completion must be off. _ and - will be interchangeable.
# HYPHEN_INSENSITIVE="true"

# Uncomment one of the following lines to change the auto-update behavior
# zstyle ':omz:update' mode disabled  # disable automatic updates
# zstyle ':omz:update' mode auto      # update automatically without asking
# zstyle ':omz:update' mode reminder  # just remind me to update when it's time

# Uncomment the following line to change how often to auto-update (in days).
# zstyle ':omz:update' frequency 13

# Uncomment the following line if pasting URLs and other text is messed up.
# DISABLE_MAGIC_FUNCTIONS="true"

# Uncomment the following line to disable colors in ls.
# DISABLE_LS_COLORS="true"

# Uncomment the following line to disable auto-setting terminal title.
# DISABLE_AUTO_TITLE="true"

# Uncomment the following line to enable command auto-correction.
# ENABLE_CORRECTION="true"

# Uncomment the following line to display red dots whilst waiting for completion.
# You can also set it to another string to have that shown instead of the default red dots.
# e.g. COMPLETION_WAITING_DOTS="%F{yellow}waiting...%f"
# Caution: this setting can cause issues with multiline prompts in zsh < 5.7.1 (see #5765)
# COMPLETION_WAITING_DOTS="true"

# Uncomment the following line if you want to disable marking untracked files
# under VCS as dirty. This makes repository status check for large repositories
# much, much faster.
# DISABLE_UNTRACKED_FILES_DIRTY="true"

# Uncomment the following line if you want to change the command execution time
# stamp shown in the history command output.
# You can set one of the optional three formats:
# "mm/dd/yyyy"|"dd.mm.yyyy"|"yyyy-mm-dd"
# or set a custom format using the strftime function format specifications,
# see 'man strftime' for details.
# HIST_STAMPS="mm/dd/yyyy"

# Would you like to use another custom folder than $ZSH/custom?
# ZSH_CUSTOM=/path/to/new-custom-folder

# Which plugins would you like to load?
# Standard plugins can be found in $ZSH/plugins/
# Custom plugins may be added to $ZSH_CUSTOM/plugins/
# Example format: plugins=(rails git textmate ruby lighthouse)
# Add wisely, as too many plugins slow down shell startup.

plugins=(
git nvm
zsh-syntax-highlighting
zsh-autosuggestions
sudo
web-search
copyfile
cd-ls
)

source $ZSH/oh-my-zsh.sh

# User configuration

# export MANPATH="/usr/local/man:$MANPATH"

# You may need to manually set your language environment
# export LANG=en_US.UTF-8

# Preferred editor for local and remote sessions
# if [[ -n $SSH_CONNECTION ]]; then
#   export EDITOR='vim'
# else
#   export EDITOR='mvim'
# fi

# Compilation flags
# export ARCHFLAGS="-arch x86_64"

# Set personal aliases, overriding those provided by oh-my-zsh libs,
# plugins, and themes. Aliases can be placed here, though oh-my-zsh
# users are encouraged to define aliases within the ZSH_CUSTOM folder.
# For a full list of active aliases, run `alias`.
#
# Example aliases
# alias zshconfig="mate ~/.zshrc"
# alias ohmyzsh="mate ~/.oh-my-zsh"
gcommit() { git add .; git commit -m "$1"; }

#Aliases
alias webstorm='_setsid webstorm'
alias idea='_setsid idea'
alias goland='_setsid goland'
alias pycharm='_setsid pycharm'
alias clion='_setsid clion'
alias datagrip='_setsid datagrip'
alias zathura='_setsid zathura'
alias studio='_setsid studio'
alias rider='_setsid rider'
alias brave='_setsid brave'
alias et='_setsid et'
alias wps='_setsid wps'
alias wpp='_setsid wpp'
alias mkdir='mkdir -v'
alias rmdir='rmdir -v'

# Code function
function code() {
                if [ $# -eq 0 ]; then
                                builtin cd "$CODE" && ls
                elif [ $# -eq 1 ]; then
                        if [ -d "$CODE/$1" ]; then
                                builtin cd "$CODE/$1" && ls
                        else
                                cdir="$(find "$CODE" -maxdepth 2 -name "*$1*" | sed -n '1p')"
                                [ -d "$cdir" ] && builtin cd "$cdir" && ls
                        fi
                elif [ $# -eq 2 ]; then
                        if [ -d "$CODE/$1/$2" ]; then
                                builtin cd "$CODE/$1/$2" && ls
                        else
                                cdir="$(find "$CODE/$1" -maxdepth 1 -name "*$2*" | sed -n '1p')"
                                [ -d "$cdir" ] && builtin cd "$cdir" && ls
                        fi
                fi
        }
		export PATH="$PATH:$HOME/.local/bin:$HOME/.config/herdr/bin"

# Inside herdr, `claude` opens in a new pane to the right (named after the project) and keeps this shell.
# Subcommands, print mode, --help/--version and anything outside herdr run in place; so does `command claude`.
claude() {
    if [[ -z $HERDR_PANE_ID || ! -t 0 || ! -t 1 ]]; then
        command claude "$@"; return
    fi
    case $1 in
        auth|mcp|config|update|upgrade|install|doctor|plugin|plugins|setup-token|migrate-installer|agents)
            command claude "$@"; return ;;
    esac
    local arg pane
    for arg in "$@"; do
        case $arg in -p|--print|-h|--help|-v|--version) command claude "$@"; return ;; esac
    done
    pane=$(herdr pane split "$HERDR_PANE_ID" --direction right --cwd "$PWD" --focus 2>/dev/null \
        | jq -r '.result.pane.pane_id // .result.pane_id // empty')
    if [[ -z $pane ]]; then
        command claude "$@"; return
    fi
    herdr pane rename "$pane" "${PWD:t}" >/dev/null
    # `command` so the new pane's shell doesn't split again
    herdr pane send-text "$pane" "command claude ${(j: :)${(q-)@}}"$'\n' >/dev/null
}
export JAVA_HOME="/usr/lib/jvm/java-17-openjdk"
export PATH=${JAVA_HOME}/bin:$PATH

export ANDROID_HOME=$HOME/Android/Sdk
export PATH=$PATH:$ANDROID_HOME/emulator
export PATH=$PATH:$ANDROID_HOME/tools
export PATH=$PATH:$ANDROID_HOME/tools/bin
export PATH=$PATH:$ANDROID_HOME/platform-tools
