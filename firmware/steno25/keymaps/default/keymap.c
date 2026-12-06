// Inner thumbers layout with the 26th key, 26 keys, direct pins. Reading order of LAYOUT:
//   26th key, called MOD (outer end of the left rows, between the two rows)
//   row 1:  S T P H  * F P L T D      (left hand, star, right hand)
//   row 2:  S K W R  * R B G S Z
//   thumbs:   A O # E U
// Physically each hand is tilted and the two stars are stacked, but the order of keys is the same.
// Pins: left pad row GP0-GP15 = left hand, stars, thumbs, 26th key; right pad row = right hand.
// See keyboard.json and SOFTWARE-PLAN.md for the table.
#include QMK_KEYBOARD_H
// The editor flags this include because the header ships with QMK, not with this
// repo. It resolves during the QMK build.
#include "keymap_steno.h"

enum layers { STENO, DESK };

// Bootloader chord: hold MOD, then press # and Z together. Each of the two keys only sets a flag;
// reset_keyboard() runs when both are down, so a single slip cannot reset the board.
// VS_OPEN is a macro for VS Code's "Open Folder": it sends Ctrl+K then Ctrl+O (Ctrl stays held for both keys).
// VS_PREVIEW sends Ctrl+K, then V without Ctrl (VS Code: open Markdown preview).
enum custom_keycodes { BOOT_KEY1 = QK_USER, BOOT_KEY2, VS_OPEN, VS_PREVIEW };

static bool boot_key1_down = false;
static bool boot_key2_down = false;
static bool shift_del_active = false;

bool process_record_user(uint16_t keycode, keyrecord_t *record) {
    switch (keycode) {
        case VS_PREVIEW:
            if (record->event.pressed) {
                SEND_STRING(SS_LCTL("k") "v");
            }
            return false;
        // Shift + Backspace sends Shift + Delete (Shift stays held). Backspace alone is unchanged.
        case KC_BSPC:
            if (record->event.pressed) {
                if (get_mods() & MOD_MASK_SHIFT) {
                    shift_del_active = true;
                    register_code(KC_DEL);
                    return false;
                }
            } else if (shift_del_active) {
                shift_del_active = false;
                unregister_code(KC_DEL);
                return false;
            }
            return true;
        case VS_OPEN:
            if (record->event.pressed) {
                SEND_STRING(SS_LCTL("ko"));
            }
            return false;
        case BOOT_KEY1:
            boot_key1_down = record->event.pressed;
            break;
        case BOOT_KEY2:
            boot_key2_down = record->event.pressed;
            break;
        default:
            return true;
    }
    if (boot_key1_down && boot_key2_down) {
        reset_keyboard();
    }
    return false;
}

const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    // The 26th key is called MOD: it is MO(DESK), held to reach the DESK layer.
    [STENO] = LAYOUT(
        MO(DESK),
        STN_S2, STN_TL, STN_PL, STN_HL, STN_ST1, STN_FR, STN_PR, STN_LR, STN_TR, STN_DR,
        STN_S2, STN_KL, STN_WL, STN_RL, STN_ST2, STN_RR, STN_BR, STN_GR, STN_SR, STN_ZR,
                        STN_A,  STN_O,  STN_N1,  STN_E,  STN_U
    ),
    // DESK layer, DRAFT (owner chose the set on 2026-11-27): hold MOD for ordinary keys. KC_NO keeps the steno
    // keys silent while MOD is held. Bootloader: MOD + # + Z (see above).
    //   left hand:  S Esc | T Shift | P copy | H paste | S(outer, second row) Win | K Ctrl | W Alt | R Tab
    //   thumbs:     A cut | O Ctrl+F (find) | # (boot chord) | E undo | U redo
    //   stars:      top Backspace (Shift + Backspace = Shift + Delete), bottom Enter
    //   right hand: F Ctrl+A, P Up, L Ctrl+S, T Ctrl+J (VS Code terminal), D VS_PREVIEW (Ctrl+K, V) | R Left, B Down, G Right, S VS_OPEN (Ctrl+K Ctrl+O) | Z (boot chord)
    [DESK] = LAYOUT(
        KC_TRNS,
        KC_ESC,  KC_LSFT, LCTL(KC_C), LCTL(KC_V), KC_BSPC, LCTL(KC_A), KC_UP,   LCTL(KC_S),    LCTL(KC_J), VS_PREVIEW,
        KC_LGUI,      KC_LCTL, KC_LALT,   KC_TAB,     KC_ENT,  KC_LEFT, KC_DOWN, KC_RGHT, VS_OPEN, BOOT_KEY2,
                          LCTL(KC_X), LCTL(KC_F), BOOT_KEY1, LCTL(KC_Z), LCTL(KC_Y)
    ),
};
