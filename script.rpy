# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define j = Character("???", image="corporate_sprite_neutral", kind=bubble, what_prefix="(", what_suffix=")")
#define jk = Character("Jay", image="corporate_sprite_neutral", kind=bubble, what_prefix="(", what_suffix=")")

# The game starts here.

init python:

    config.rollback_enabled = False
    renpy.music.register_channel("sound1", "bgs")
    renpy.music.register_channel("sound2", "sfx", loop=False)
    filingKey_clicked = False
    techID_clicked = False
    techDisk_clicked = False
    paperStack_clicked = False
    manual_clicked = False
    doorknob_clicked = False
    usbDrive_clicked = False
    passcode_clicked = False
    deadPlant_clicked = False
    filingCabinet_clicked = False #
    todoList_clicked = False
    listInDrawer_clicked = False #
    printer_clicked = False
    breakerBox_clicked = False
    musicPlayer_clicked = False
    flyersInDrawer_clicked = False #
    plantHappy_clicked = False #
    ending_achieved = False
    messageHallway31_shown = False
    messageHallway

    class Inventory():
        def __init__(self, items, no_of_items):
            self.items = items
            self.no_of_items = no_of_items

        def add_item(self, item):
            renpy.play(inventory, channel="sound2")
            self.items.append(item)
            self.no_of_items += 1

        def remove_item(self, item):
            renpy.play(inventory, channel="sound2")
            self.items.remove(item)
            self.no_of_items -= 1
            
        #def list_items(self):
            #if len(self.items) < 1:
                #renpy.say("I'm not carrying anything.")
            #else:
                #renpy.say("I'm carrying:")
                #for #item in self.items:
                    #renpy.notify(f"{item.name}, {item.description}.")

    class InventoryItem():
        def __init__(self, name, description):
            self.name = name
            self.description = description

style default:
    font "typewriter.ttf"

label start:
    
    $ config.rollback_enabled = False
    default inventory = Inventory([], 0)
    define filing_room_key = InventoryItem("Key", "A key that's labeled F for the filing room.")
    define tech_ID = InventoryItem("Tech ID", "The tech guy's ID badge.")
    define tech_disk = InventoryItem("Tech Disk", "A disk from the tech guy's room.")
    define paper_stack = InventoryItem("Paper Stack", "I have to file these.")
    define instruction_manual = InventoryItem("Instruction Manual", "For the Breaker Room.")
    define doorknob = InventoryItem("Doorknob", "I guess I could jam it back in.")
    define usb_drive = InventoryItem("USB", "I wonder what's on it.") 
    define passcode = InventoryItem("Passcode", "For the computer in the Printer Room.")
    define dead_plant = InventoryItem("Sad Plant", "I want to cheer it up.")
    define todo_list = InventoryItem("To-Do List", "From 301; I said I'd put this in 202.")
    define flyers = InventoryItem("Flyers", "For drawers in Room 304.")
    play sound1 jazz
    scene black
    "..zzzzzz.."
    "..zzzZZZZzzzzzzzzzz.."
    "..."
    "…uuugh…"
    "You slowly wake up, blinking the blurriness from your eyes. Evidently, you fell asleep during your shift again."
    pause 0.5
    show corporate_bg_cubicle
    show corporate_bg_cubicle with fade:
        zoom 1.0 xalign 0.5 yalign 0.5
    hide corporate_bg_cubicle with fade
    show corporate_bg_cubicle with fade
    pause 0.5 
    hide corporate_bg_cubicle with fade
    pause 0.2
    show corporate_bg_cubicle with hpunch
    pause 0.5
    show corporate_sprite_surprised at left with moveinleft
    j "Dang it… did someone knock?"
    hide corporate_sprite_surprised
    "You stand up and walk to the door of your cubicle, looking around."
    pause 1.0
    show corporate_sprite_neutral at left
    "…there’s no one there."
    show corporate_sprite_thinking at left
    j "What time is it? Did everyone leave already?"
    j "...the clocks all reset. Maybe the power went out."
    show corporate_sprite_frowning at left
    j "My phone’s dead, too. Wonderful."
    show corporate_sprite_thinking at left
    j "Past my shift or not, I’d better get these papers filed, or I’ll lose my job."
    j "Let me grab this stack and bring it to the filing room."
    j "I should also do some of the stuff I said I would help people with."
    pause 0.5
    hide corporate_sprite_neutral
    hide corporate_sprite_thinking
    hide corporate_sprite_frowning
    hide corporate_sprite_surprised
    pause 1.0
    if ending_achieved:
        return
    else:
        jump room303
    return

label room301:
    if todoList_clicked:
        jump room301Without
    else:
        scene corporate_bg_301_dialogue
        "(There's a to-do list that I said I'd grab and put in 202.)"
        call screen screenRoom301
    return
label room301Without:
    scene black
    call screen screenRoom301Without
    return
label room302:
    scene black
    if techID_clicked:
        jump room302Without
    else:
        call screen screenRoom302
    return
label room302Without:
    scene black
    call screen screenRoom302Without
    return
label room303:
    if ending_achieved:
        return
    scene black
    if paperStack_clicked:
        jump room303Without
    else:
        scene black
        call screen screenRoom303
    return
label room303Without:
    scene corporate_bg_cubicle_dialogue
    show corporate_sprite_thinking at left
    "(Great. Filing room... should be two doors down, if I’m remembering correctly.)"
    hide corporate_sprite_thinking
    call screen screenRoom303Without
    return
label room304:
    if deadPlant_clicked:
        jump room304Without
    else:
        scene corporate_bg_304_dialogue
        show corporate_sprite_frowning at left
        "(Man, that’s a sad plant. I should probably try and cheer it up somehow.)"
        hide corporate_sprite_frowning
        call screen screenRoom304
    return
label room304Without:
    scene black
    call screen screenRoom304Without
    return
label roomFiling:
    scene black
    call screen screenFiling
    return
label room201: #breaker room
    scene black
    call screen screenRoom201
    return
label room202:
    scene black
    call screen screenRoom202
    return
label room203:
    scene black
    call screen screenRoom203
    return
label room204:
    scene corporate_bg_204_dialogue
    if usbDrive_clicked:
        pass
    else:
        show corporate_sprite_thinking at left
        "I think the USB is in here somewhere..."
        hide corporate_sprite_thinking
    call screen screenRoom204
    return
label roomPrinting:
    scene black
    call screen screenPrinting
    return
label roomPrintingDark:
    if breakerBox_clicked:
        jump roomPrinting
    else:
        scene corporate_bg_printerroom_dark_dialogue
        show corporate_sprite_frowning at left
        "Hmm. I guess I have to go the the breaker room."
        show corporate_sprite_thinking at left
        "That's in room 201."
        show corporate_sprite_neutral at left
        "I think instructions are on the computer."
        show corporate_sprite_thinking at left
        "There's one in 204."
        hide corporate_sprite_frowning
        hide corporate_sprite_thinking
        hide corporate_sprite_neutral
        call screen screenPrintingDark
    return
label hallwayThird1:
    if  flyersInDrawer_clicked and plantHappy_clicked:
        $ ending_achieved = True
        jump takeOffMaskEnding
    if messageHallway31_shown:
        pass
    else:
        scene corporate_bg_hallway_3_dialogue
        show corporate_sprite_surprised at left
        "(Man, it’s eerily quiet. Surely someone’s got to be around still, right?)"
        hide corporate_sprite_surprised
        $ messageHallway31_shown = True
    call screen screenHallwayThird1
    return
label hallwayThird2:
    if flyersInDrawer_clicked and plantHappy_clicked:
        $ ending_achieved = True
        jump takeOffMaskEnding
    if doorknob_clicked:
        scene corporate_bg_hallway_3_2_dialogue
        show corporate_sprite_neutral at left
        "The doorknob fit perfectly."
        hide corporate_sprite_neutral
        call screen screenHallwayThird2
    else:
        jump hallwayThird2Without
    return
label hallwayThird2Without:
    scene black
    call screen screenHallwayThird2Without
    return
label hallwaySecond1:
    scene black
    call screen screenHallwaySecond1
    if flyersInDrawer_clicked and plantHappy_clicked:
        $ ending_achieved = True
        jump takeOffMaskEnding
    return
label hallwaySecond2:
    if flyersInDrawer_clicked and plantHappy_clicked:
        $ ending_achieved = True
        jump takeOffMaskEnding
    else:
        scene corporate_bg_hallway_2_dialogue
        show corporate_sprite_thinking at left
        "(There’s a couple other things I have to do for people around the office.)"
        "(I’ll stick around until I finish what I can for everyone.)"
        if flyersInDrawer_clicked:
            pass
        else:
            "(I need to print out some flyers for 302.)"
        hide corporate_sprite_thinking
        call screen screenHallwaySecond2
    return
label takeOffMaskEnding:
    scene black
    show corporate_sprite_thinking at left
    "(I think that should be it. There’s not much else I can do around here.)"
    "(Dang it, this mask has been killing me.)"
    "(I don’t think there’s even a point in wearing it, there’s no-one around.)"
    "You loop your finger through the strap connecting the mask to your ear, and tug."
    hide corporate_sprite_thinking
    "All of a sudden, your vision bla-" with vpunch
    return

screen screenRoom201(): #breaker room
    imagemap auto "corporate_bg_201_%s.png":
        hotspot (30, 297, 253, 381) action Jump("choiceBreakerBox")
        hotspot (938, 442, 83, 110) action Function(renpy.notify, "")
        hotspot (4, 6, 1906, 269) action Function(renpy.notify, "")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice201")
screen screenRoom202():
    imagemap auto "corporate_bg_202_%s.png":
        hotspot (667, 167, 647, 306) action Function(renpy.notify, "Facts about plants liking music.")
        hotspot (402, 720, 277, 313) action Jump("choiceDoorknob")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice202")
screen screenRoom203():
    imagemap auto "corporate_bg_203_%s.png":
        hotspot (564, 523, 219, 138):
            action Jump("choiceMusic")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice203")
screen screenRoom204():
    imagemap auto "corporate_bg_204_%s.png":
        hotspot (402, 720, 277, 313):
            action Jump("choiceUSB")
        hotspot (891, 454, 237, 128):
            if passcode_clicked:
                action Jump("choiceManual")
            else:
                action Function(renpy.notify, "Needs a USB.")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice204")
screen screenPrinting():
    imagemap auto "corporate_bg_printerroom_%s.png":
        hotspot (285, 439, 668, 608) action Jump("choicePrint")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choicePrinting")
screen screenPrintingDark():
    imagemap auto "corporate_bg_printerroom_dark_%s.png"
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choicePrinting")
screen screenRoom301():
    imagemap auto "corporate_bg_301_%s.png":
        hotspot (405, 721, 280, 317) action Jump("choiceFilingKey")
        hotspot (793, 285, 112, 121) action Jump("choiceToDoList")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice301")
screen screenRoom301Without():
    imagemap auto "corporate_bg_301(withouttodolist)_%s.png":
        hotspot (405, 721, 280, 317) action Jump("choiceFilingKey")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice301")
screen screenRoom302():
    imagemap auto "corporate_bg_302_%s.png":
        hotspot (658, 151, 73, 207):
            action Jump("choiceID")
        hotspot (402, 720, 277, 313):
            action Jump("choiceCD")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice302")
screen screenRoom302Without():
    imagemap auto "corporate_bg_302(withoutID)_%s.png":
        hotspot (402, 720, 277, 313):
            action Jump("choiceCD")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice302")
screen screenRoom303():
    imagemap auto "corporate_bg_cubicle_%s.png":
        hotspot (1250, 547, 167, 121):
            action ShowMenu("choicePaperStack")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action ShowMenu("choice303")
screen screenRoom303Without():
    imagemap auto "corporate_bg_cubicle(withoutpaperwork)_%s.png"
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice303")
screen screenRoom304():
    imagemap auto "corporate_bg_304_%s.png":
        hotspot (1279, 485, 129, 171):
            action Jump("choiceDeadPlant")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice304")
screen screenRoom304Without():
    imagemap auto "corporate_bg_304(withoutplant)_%s.png"
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choice304")
screen screenFiling():
    imagemap auto "corporate_bg_filingroom_%s.png":
        hotspot (169, 302, 283, 770): 
            if filingKey_clicked:
                action Jump("choiceFile")
            else:
                action Function(renpy.notify, "Locked. Maybe 301 has the key.")
        hotspot (1462, 292, 295, 784):
            if filingKey_clicked:
                action Jump("choiceFile")
            else:
                action Function(renpy.notify, "Locked. Maybe 301 has the key.")
    imagebutton:
        idle "footsteps.png" 
        xalign 1.0
        yalign 0.0
        action Jump("choiceFiling")
screen screenHallwayThird1():
    imagemap auto "corporate_bg_hallway_3.1_%s.png":
        hotspot (152, 175, 410, 718) action Jump("room301")
        hotspot (752, 173, 420, 717) action Jump("room302")
        hotspot (1350, 175, 417, 715) action Jump("room303")
    imagebutton:
        idle "arrowRight.png"
        xalign 1.0
        yalign 0.5
        if doorknob_clicked:
            action Jump("hallwayThird2")
        else:
            action Jump("hallwayThird2Without")
screen screenHallwayThird2():
    imagemap auto "corporate_bg_hallway_3.2(withdoorknob)_%s.png":
        hotspot (152, 175, 410, 718) action Jump("room304")
        hotspot (752, 173, 420, 717) action Jump("roomFiling")
        hotspot (1350, 175, 417, 715):
            if techID_clicked:
                action Jump("hallwaySecond2")
            else:
                action Function(renpy.notify, "Lost my ID. Maybe someone's in 302.")
    imagebutton:
        idle "arrowLeft.png" 
        xalign 0.0
        yalign 0.5
        action Jump("hallwayThird1")
screen screenHallwayThird2Without():
    imagemap auto "corporate_bg_hallway_3.2(nodoorknob)_%s.png":
        hotspot (152, 175, 410, 718) action Function(renpy.notify, "Needs a doorknob.")
        hotspot (752, 173, 420, 717) action Jump("roomFiling")
        hotspot (1350, 175, 417, 715):
            if techID_clicked:
                action Jump("hallwaySecond2")
            else:
                action Function(renpy.notify, "Lost my ID. Maybe someone's in 302.")
    imagebutton:
        idle "arrowLeft.png" 
        xalign 0.0
        yalign 0.5
        action Jump("hallwayThird1")
screen screenHallwaySecond1():
    imagemap auto "corporate_bg_hallway_2.1_%s.png":
        hotspot (152, 175, 410, 718) action Jump("room201")
        hotspot (752, 173, 420, 717) action Jump("room202")
        hotspot (1350, 175, 417, 715) action Jump("room203")
    imagebutton:
        idle "arrowRight.png"
        xalign 1.0
        yalign 0.5
        action Jump("hallwaySecond2")
screen screenHallwaySecond2():
    imagemap auto "corporate_bg_hallway_2.2_%s.png":
        hotspot (152, 175, 410, 718) action Jump("room204")
        hotspot (752, 173, 420, 717) action Jump("roomPrintingDark")
        hotspot (1350, 175, 417, 715) action Jump("hallwayThird2")
    imagebutton:
        idle "arrowLeft.png" 
        xalign 0.0
        yalign 0.5
        action Jump("hallwaySecond1")

menu choiceFilingKey:
    "Pick up the filing key."if (filingKey_clicked == False):
        $ inventory.add_item(filing_room_key)
        $ filingKey_clicked = True
        if todoList_clicked:
            jump room301Without
        else:
            jump room301
    "Nothing here.":
        if todoList_clicked:
            jump room301Without
        else:
            jump room301
menu choiceToDoList:
    "Take To-Do List." if (todoList_clicked == False):
        $ inventory.add_item(todo_list)
        $ todoList_clicked = True
        jump room301Without
    "Nothing here.":
        if todoList_clicked:
            jump room301Without
        else:
            jump room301
menu choiceCD:
    "Pick up the CD disk." if (techDisk_clicked == False):
        $ inventory.add_item(tech_disk)
        $ techDisk_clicked = True
        if techID_clicked:
            jump room302Without
        else:
            jump room302
    "Put in flyers." if printer_clicked and (flyersInDrawer_clicked == False):
        if printer_clicked:
            $ inventory.remove_item(flyers)
            $ flyersInDrawer_clicked = True
        else:
            "(I need the flyers.)"
        if techID_clicked:
            jump room302Without
        else:
            jump room302
    "Nothing here.":
        if techID_clicked:
            jump room302Without
        else:
            jump room302
menu choicePaperStack:
    "Pick up the stack of papers." if (paperStack_clicked == False):
        $ inventory.add_item(paper_stack)
        $ paperStack_clicked = True
        jump room303Without
    "Nothing here.":
        if paperStack_clicked:
            jump room303Without
        else:
            jump room303
menu choiceManual:
    "Jot down instructions." if (manual_clicked == False) and usbDrive_clicked:
        $ inventory.add_item(instruction_manual)
        $ manual_clicked = True
        jump room204
    "Nothing here.":
        jump room204
menu choiceDoorknob:
    "Put in list and pick up a... doorknob?" if (doorknob_clicked == False):
        $ inventory.remove_item(todo_list)
        $ listInDrawer_clicked = True
        $ inventory.add_item(doorknob)
        $ doorknob_clicked = True
        jump room202
    "Nothing here.":
        jump room202
menu choiceUSB:
    "Pick up the USB drive." if (usbDrive_clicked == False):
        $ inventory.add_item(usb_drive)
        $ usbDrive_clicked = True
        jump room204
    "Nothing here.":
        jump room204
menu choiceDeadPlant:
    "Pick up the plant." if (deadPlant_clicked == False):
        $ inventory.add_item(dead_plant)
        $ deadPlant_clicked = True
        jump room304Without
    "Nothing here.":
        if deadPlant_clicked:
            jump room304Without
        else:
            jump room304
menu choiceFile:
    "File the papers." if (passcode_clicked == False):
        if paperStack_clicked:
            $ inventory.remove_item(paper_stack)
            $ inventory.remove_item(filing_room_key)
            $ filingCabinet_clicked = True
            "(There’s a loose piece of paper here with some passcodes for people’s computers.)"
            "(Weirdly enough, all of the names have been redacted or something.)"
            $ inventory.add_item(passcode)
            $ passcode_clicked = True
        else:
            "(I need the papers to file.)"
        jump roomFiling
    "Nothing here.":
        jump roomFiling
menu choicePrint:
    "Print flyers using USB." if (printer_clicked == False):
        if usbDrive_clicked:
            $ inventory.remove_item(usb_drive)
            $ printer_clicked = True
            $ inventory.add_item(flyers)
        jump roomPrinting
    "Nothing here.":
        jump roomPrinting
menu choiceID:
    "Get the tech guy's ID." if (techID_clicked == False):
        $ inventory.add_item(tech_ID)
        $ techID_clicked = True
        "(His picture's scratched up, but the barcode's fine.)"
        "(I wonder if there's anything else useful in the drawers.)"
        jump room302Without
    "Nothing here.":
        if (techID_clicked):
            jump room302Without
        else:
            jump room302
menu choiceBreakerBox:
    "Follow the instructions." if (breakerBox_clicked == False):
        if manual_clicked:
            $ inventory.remove_item(instruction_manual)
            $ breakerBox_clicked = True
        else:
            "(I need a manual.)"
        jump room201
    "Nothing here.":
        jump room201
menu choiceMusic:
    "Play the music for the plant." if (musicPlayer_clicked == False) and (plantHappy_clicked == False):
        if techDisk_clicked and deadPlant_clicked:
            $ inventory.remove_item(tech_disk)
            $ inventory.remove_item(dead_plant)
            $ musicPlayer_clicked = True
            $ plantHappy_clicked = True
            play sound1 bright
            show corporate_sprite_surprised at left
            "(Maybe it'll cheer up by tomorrow...)"
            hide corporate_sprite_surprised
        else:
            "(I need both the CD and plant.)"
        jump room203
    "Nothing here.":
        jump room203
menu choice201:
    "Leave Breaker Room: Room 201.":
        jump hallwaySecond1
menu choice202:
    "Leave Room 202.":
        jump hallwaySecond1
menu choice203:
    "Leave Room 203.":
        jump hallwaySecond1
menu choice204:
    "Leave Room 204.":
        jump hallwaySecond2
menu choicePrinting:
    "Leave Printing Room.":
        jump hallwaySecond2
menu choice301:
    "Leave Room 301.":
        jump hallwayThird1
menu choice302:
    "Leave Room 302.":
        jump hallwayThird1
menu choice303:
    "Leave your cubicle: Room 303.":
        jump hallwayThird1
menu choice304:
    "Leave Room 304.":
        jump hallwayThird2
menu choiceFiling:
    "Leave the Filing Room.":
        jump hallwayThird2



