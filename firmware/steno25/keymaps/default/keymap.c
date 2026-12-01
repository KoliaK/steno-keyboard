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
enum custom_keycodes { BOOT_KEY1 = QK_USER, BOOT_KEY2 };

static bool boot_key1_down = false;
static bool boot_key2_down = false;

bool process_record_user(uint16_t keycode, keyrecord_t *record) {
    switch (keycode) {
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
        STN_S1, STN_TL, STN_PL, STN_HL, STN_ST1, STN_FR, STN_PR, STN_LR, STN_TR, STN_DR,
        STN_S2, STN_KL, STN_WL, STN_RL, STN_ST2, STN_RR, STN_BR, STN_GR, STN_SR, STN_ZR,
                        STN_A,  STN_O,  STN_N1,  STN_E,  STN_U
    ),
    // DESK layer, DRAFT (owner chose the set on 2026-11-27): hold MOD for ordinary keys. KC_NO keeps the steno
    // keys silent while MOD is held. Bootloader: MOD + # + Z (see above).
    //   left hand:  S Esc | T Tab | P paste | H copy | S(outer, second row) Alt+Tab | K Alt | W Ctrl | R Shift
    //   thumbs:     A cut | O Space | # (boot chord) | E undo | U redo
    //   stars:      top Backspace, bottom Enter
    //   right hand: F Ctrl+A, P Up, L Ctrl+Backspace, T PageUp, D Delete | R Left, B Down, G Right, S PageDown | Z (boot chord)
    [DESK] = LAYOUT(
        KC_TRNS,
        KC_ESC,  KC_TAB,  LCTL(KC_V), LCTL(KC_C), KC_BSPC, LCTL(KC_A), KC_UP,   LCTL(KC_BSPC), KC_PGUP, KC_DEL,
        LALT(KC_TAB), KC_LALT, KC_LCTL,   KC_LSFT,    KC_ENT,  KC_LEFT, KC_DOWN, KC_RGHT, KC_PGDN, BOOT_KEY2,
                          LCTL(KC_X), KC_SPC, BOOT_KEY1, LCTL(KC_Z), LCTL(KC_Y)
    ),
};
