#!/usr/bin/env bash
# ring_merlin.sh - make the house Asterisk PBX place a test call to one of the
# Merlin 410's line jacks (extensions 141-144, FXS ports on the GXW4216).
#
# Usage: ring_merlin.sh [EXT=141] [--dry-run] [--silent] [--seconds=N]
# --seconds=N (1-240, default 120): the far end hangs up N s after the answer.
# --silent: when answered, the far end is silent (application Wait) instead of hold music.
#
# Path:  lyra -> ssh $RING_MERLIN_JUMP (sagitta)
#             -> ssh -i ~/.ssh/id_ansible $RING_MERLIN_PBX (Asterisk VM)
#             -> sudo -n asterisk -rx '<cli command>'
#
# Real run:  channel originate PJSIP/<EXT> application MusicOnHold default,<N>
#   - Same dial string the [internal] dialplan uses: Dial(PJSIP/<EXT>,25).
#   - The CLI originate is asynchronous: this script returns at once.
#   - Unanswered, the line rings for 30 s (fixed timeout of the CLI originate
#     command), then Asterisk gives up.
#   - Answered, the party hears the PBX's default hold music for up to 120 s,
#     then Asterisk hangs up. Hanging up the phone ends it sooner.
#   - No caller ID is set, so the gateway sends whatever it does for an
#     anonymous/empty caller.
# --dry-run: runs only "pjsip show endpoint <EXT>" (read-only) and prints the
#   endpoint/contact lines; nothing rings.
#
# This script changes no configuration on sagitta, the VM or the gateway: it
# issues one Asterisk CLI command and nothing else. No reloads, no file edits.
set -euo pipefail

# The two hops are set in the environment (kept out of the public repository).
JUMP=${RING_MERLIN_JUMP:?set RING_MERLIN_JUMP to the jump host, as user@host}
PBX=${RING_MERLIN_PBX:?set RING_MERLIN_PBX to the Asterisk VM, as user@host}
SSH_OPTS="-o BatchMode=yes -o ConnectTimeout=5"
MOH_SECONDS=120

ext=141
dry=0
silent=0
for a in "$@"; do
    case "$a" in
        --dry-run) dry=1 ;;
        --silent) silent=1 ;;
        --seconds=[1-9]|--seconds=[1-9][0-9]|--seconds=1[0-9][0-9]|--seconds=2[0-3][0-9]|--seconds=240) MOH_SECONDS=${a#--seconds=} ;;
        141|142|143|144) ext=$a ;;
        -h|--help) sed -n '2,25p' "$0"; exit 0 ;;
        *) echo "ring_merlin.sh: refusing '$a' (only 141, 142, 143, 144 and --dry-run are accepted)" >&2
           exit 2 ;;
    esac
done

if [ "$dry" = 1 ]; then
    cli="pjsip show endpoint $ext"
else
    cli="channel originate PJSIP/$ext application MusicOnHold default,$MOH_SECONDS"
    [ "$silent" = 1 ] && cli="channel originate PJSIP/$ext application Wait $MOH_SECONDS"
fi

# $cli contains only letters, digits, spaces, '/' and ',' so this nesting is safe.
vm_cmd="sudo -n asterisk -rx '$cli'"
hop2="ssh $SSH_OPTS -i ~/.ssh/id_ansible $PBX \"$vm_cmd\""

echo "remote command (on $PBX via $JUMP): $vm_cmd"

if [ "$dry" = 1 ]; then
    # shellcheck disable=SC2086
    out=$(ssh $SSH_OPTS "$JUMP" "$hop2")
    # Endpoint state and registered contact only; the full dump is long.
    printf '%s\n' "$out" | grep -E "^ *(Endpoint|Contact): +$ext/" || {
        echo "ring_merlin.sh: endpoint $ext not found in PBX output" >&2
        exit 1
    }
    echo "dry run: nothing was originated"
else
    # shellcheck disable=SC2086
    ssh $SSH_OPTS "$JUMP" "$hop2"
    echo "originate sent at $(date '+%H:%M:%S.%3N'): rings up to 30 s; if answered, $([ "$silent" = 1 ] && echo silence || echo hold music) for up to ${MOH_SECONDS} s"
fi
