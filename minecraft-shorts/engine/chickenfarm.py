"""THE LAVA CHICKEN FARM of "Lava Chicken" (film `lavachicken`, story stories/lavachicken.json): a player's automatic
cooked-chicken farm as the 26.3 client classes allow it, and the bearded farmer. New module; edits no other file.

Everything is transcribed from the Java Edition 26.3 client classes (named next to each number below and in FACTS)
and drawn with the game's own textures and models through engine.mcassets / engine.blocks / engine.fixtures /
engine.animals / engine.players / engine.fx, which this module imports and never copies. Blender axes as everywhere:
+X east, +Y north, +Z up, 1 block = 1 unit, characters face -Y at yaw 0, 24 fps (20 game ticks per second: 1 tick =
1.2 frames, TICK). Frames are film frames.

THE MACHINE (cooker): the common slab-over-hopper design (Minecraft Wiki, Tutorial: Chicken farming). Seen from the
room in front of it (the front) with facing="east", front="south", the dispenser is at the LEFT end and the eggs fly
left to right; from behind the slot (a back camera) the dispenser is on the RIGHT and they fly right to left (local
u = along `facing`, v = toward the back):

      z+3   hopper (Mom's: the coop's middle bowl, flush with the barn floor; `coop` more on each side point into it)
      z+2   hopper  | stone cap over the lava and over the signs
      z+1   hopper  | LAVA x length   (the ceiling)     front: standing oak signs (they hold the lava in)
      z 0   DISPENSER -> smooth_stone_slab (bottom) x length    front: GLASS (module-drawn: back faces culled)
      z-1   stone   | hopper -> hopper -> ... -> hopper (the last points to the front) -> hopper under the glass
      z-2                                                         -> CHEST sunk in the room's floor (top 1/8 below it)
      the back wall (stone bricks) and the end wall (stone) close it; the tube = the hoppers above the dispenser.

  A chick on a slab stands at z 0.5 with its box (0.3 x 0.4) ending at 0.9, a tenth under the lava (z 1.0); a grown
  chicken (0.4 x 0.7) reaches 1.2: its box is in the lava, it burns. The brief's "chicks in a hopper bowl under the
  lava" cannot work: a bowl's floor is at 11/16, a chick in it reaches 1.0875 and burns (checked in the self-test).

PUBLIC API
  cooker(where, dispenser, facing="east", front="south", length=4, tube=3, coop=1, name="cooker", signs=True,
         sign_lines=("", "Lava", "Chicken", ""), sign_at=None, chest=True, wall="stone", back="stone_bricks",
         ceiling_watts=CEILING_WATTS, front_watts=FRONT_WATTS, board_watts=BOARD_WATTS, glass_watts=GLASS_WATTS,
         back_watts=BACK_WATTS, color=None, bounce=False) -> dict
      THE MACHINE, built into the World of `where` = the village builder b INSIDE village.build_village(scene,
      edit=hook) (or a fixtures.site). `dispenser` = its cell; the slot runs `length` cells along `facing`; `front`
      (at right angles) is the side of the room. CALL IT LAST IN THE HOOK (after the set's earth, room, ladder):
      it pops its cutaway cells out of the World and then builds the glass and the lava, which read the World.
      Its result is also v.sets[name]. Lights (in the game's block-light colour at the level each stands in for,
      block_light_color; color= overrides): the lava's Fluid lights are the module's four - down onto the slot
      (shadowless: block light casts no entity shadows), toward the room, on the sign boards, and on the glass row's
      room faces (shadowless, plain falloff, 0.05 in front of them: the game lights them at the room cell's level
      12; the front light stands behind them) - plus the BACK FILL (shadowless, in the back cutaway facing the slot,
      level 13), off until Cooker.from_behind() keys it on for a shot. bounce=False (default): only these lights
      light the slot, as block light does in the game (lit stone under the lava G/R 0.97 in palette_check);
      bounce=True also lets the full-bright lava texture light its surroundings diffusely (a salmon-pink slab and
      poof: G/R 0.85, fails the stone rule). Anchors the set has not dug free are kept in the result only
      ("unregistered").
      Registers anchors (Village.anchors / yaws) and cutaways (meshed by finish()):
        <name>_back   the back wall (cameras behind the slot: use Cooker.from_behind(st, shot), which also turns the
                      back fill on; without it the slab, hopper and floor backs it reveals render black). A back
                      camera sees the lava's BACK face (an orange wall over the slot), not its underside.
        <name>_end    the end wall's column on the slot's line (a camera looking back along the slot: the ceiling
                      straight over the chicks, beats 7 and 19)
        <name>_west   the shell beside the tube above the dispenser (a tilt down the tube). The two cells behind
                      and under the dispenser (role "shell") stay solid: its back is never bared (no redstone behind
                      it), so a tilt may end on the lowest hopper with the section's stone under it
        <name>_glass  the module's glass blocks
      Anchors (world points; yaw in Village.yaws where a facing makes sense):
        <name>_chick_<u> / _chick_<u>_front / _chick_<u>_back   on slab u (1 = the dispenser end): middle, 0.22
                       from the glass, 0.22 from the back wall. THE MIDDLE IS THE EGG'S LINE: park chicks at _front
                       or _back while an egg flies (fire() checks it)
        <name>_window_<u>   Steve on the room floor 0.4 in front of the glass, in the gap between the posts of
                       signs u and u + 1 (u = 1 .. length - 1), facing it: where he reaches over the glass
        <name>_chest_stand  in front of the chest, facing it        <name>_hen_center / _hen_<j>_center: the bowls
        <name>_dispenser_target / _wall_target / _ceiling_target / _sign_target    look and focus points
  cut(where, name, cells) -> [cells]       any other cells of the World as a camera cutaway (the set's earth over the
                                           room, the soil beside the tube): popped out of the World now, meshed by
                                           finish() into Village.cutaways[name]. Before cooker() for cells that touch
                                           the glass or the lava.
  finish(v, name="cooker") -> Cooker       AFTER build_village: meshes every cut() and the machine's cutaways.
  Cooker (the built machine)
      .frame (local axes) .length .tube .cells {role: [cells]} .hoppers {name: fixtures.Hopper} (collect_1 ..
      collect_<L>, feed, tube_1 .. tube_<tube> (tube_<tube> = Mom's), coop_<j>) .chest (fixtures.Chest) .lava
      (fixtures.Fluid; its .lights are the module's four lava lights) .back_fill (the from_behind() light) .glass
      .sign .anchors .yaws .cutaways .floor_z (slab top) .ceiling_z (lava underside) .hen_z (bowl floor)
      .egg_start .cooked (cook() records)
      register(st)                         chest and lava into st.cast: st.use(s, ck.chest, ck.lava) in every shot
                                           that sees them (a registered fixture is hidden in the others)
      lay(hen, frame, hopper=None, busy_since=None, item="egg", seed=0, stage=None, shot=None) -> DroppedItem | None
          Chicken.aiStep: the egg pops out at her feet (ItemEntity toss: 0.2 up, +-0.1 sideways, kept in the bowl
          by its walls) and the hopper under her takes it the moment its 8-tick pause is over: seen only while the
          hopper is busy. busy_since = the frame the hopper last moved an item (default one tick before: the longest
          the game shows an egg, 7 ticks = 9 frames); busy_since=False: an idle hopper takes it on its spawn
          tick, nothing is drawn (returns None).
      route(frame_in, hops=None) -> frame  the frame the egg is in the dispenser: hops (default tube) x 8 ticks.
                                           Nothing is drawn in between: hoppers never show what they carry.
      fire(frame, item="egg", spread="hero", hatch=1, chick=None, others=(), camera=None, seed=0, smoke=True,
           near=None, strict=True, stage=None, shot=None, glow=0.3, since=None, streak=False) -> dict
          The dispenser throws an egg ON `frame`: the egg item as a camera-facing sprite on the game's flight (1.1
          blocks a tick, gravity 0.03, drag 0.99), hidden from the hit on; 8 egg ITEM particles at the hit point;
          10 dark smoke puffs at the mouth (smoke=False: none; at this size a wisp, hardly seen in the proofs);
          `hatch` chicks (0, 1, 4 or "game" = drawn from seed: 1 in 8, then 1 in 32 four) = `chick` (an Animal, or a
          list) placed ON the hit frame where the game puts it (hatch_spot: its centre at the egg point, out of the
          wall by half its width, its feet at max(0.5, egg z - 0.2): on the slab at once; only an egg that hit the
          wall above 0.7 leaves it 0.0-0.05 up, and it drops that), facing back the way the egg came. spread: "hero"
          (the game's spread that reaches the end wall lowest), None (no spread: in a slot longer than 2 the egg
          breaks on the FLOOR), "game" (drawn from seed) or (su, sv, sz) within +-EGG_SPREAD. others = the chicks in
          the slot: an egg that meets one breaks on it (ThrownEgg.onHitEntity). strict raises if a chick in `others`
          is hit, or if a newborn's box would touch the lava (no egg of the game does that in this slot: newborns'
          tops reach 0.95 at most). No free place (hatch_spot None): no chick, as in the game. The chick is hidden
          from `since` (default: the first frame of `shot`, else the whole film before) until it hatches. near=None:
          hidden for its first 2 ticks when the camera is within 3.5 blocks (ThrowableProjectile
          .shouldRenderAtSqrDistance), from the shot's camera. The egg is drawn one tick late (the client draws the
          position of the tick before, lerped): from a camera more than 3.5 blocks off the mouth on the 5 frames
          launch .. +4 at u 1.2, 1.2, 1.93, 2.83, 3.73 (the mouth is at 1.2, the end wall of a 4-long slot at 5.0),
          from a nearer camera on +3 and +4 only; it is gone on +5 with the burst at the wall, 1.28 blocks past its
          last drawn place. Frame the flight wide enough to hold u 2.8-3.7; a close shot of the wall alone sees the
          crumbs and the chick appear from nothing.
          streak=False: the egg has no motion blur (the game draws a crisp egg every frame; at 0.9 block a frame the
          film's half-frame shutter smears it into a faint haze, measured); streak=True keeps the film's blur.
          Returns dict(frame_launch, frame_hit (first frame the burst shows and the egg is gone), time_hit, hit
          ('wall' | 'floor' | 'front' | 'back' | 'chick:<name>'), point, spread, egg (holder object), burst (fx),
          smoke (fx or None), chicks [Animal], hatched, track [world points per tick]).
      flight(spread=(0, 0, 0), others=(), frame=None) -> dict      the numbers only (local + world)
      hatch_spot(p) -> local feet | None   Entity.fudgePositionAfterSizeChange for a newborn at the local egg point p
      hero_spread(z=0.56) -> (0, 0, sz)    the spread whose egg hits the end wall at local height z (a slab top is
                                           0.5, the lava 1.0; a newborn stands at max(0.5, z - 0.2), top + 0.4)
      wall_chance(n=20000, seed=1) -> share of the game's eggs that reach the end wall (length 4: about 0.21)
      cook(adult, frame, camera=None, feathers=0, seed=0, stage=None, shot=None, village=None, strict=True) -> dict
          cook() below with the collection hopper under the chicken and the lava's underside as the ceiling; adds
          'tip' ((du, dv), side) and 'head'. strict raises when the dying body tips into a cutaway a camera sees
          through while it lies there (checked again by from_behind()): turn it first with tip_yaw().
      tip_side(adult, frame) -> ((du, dv), 'end' | 'dispenser' | 'front' | 'back', head, cells)   where it tips
          (animals' die(): to its LEFT); tip_yaw(toward="end") -> the yaw that tips it that way ('end' / 'dispenser'
          keep it in the slot: it faces the room or the back wall)
      from_behind(st, shot)                st.see_through(shot, '<name>_back') and the back fill on for that shot
                                           only (and the tip check above)
      reach(player, chick, frame) -> dict(ok, distance, blocked)       Player.isWithinEntityInteractionRange (3.0
                                           from the eye to the box) and the pick ray against the machine's outlines
                                           (glass full, sign = its 8-px post column, slab, stone): the lava does not
                                           stop it (ClipContext.Fluid.NONE)
      feed(player, chick, frame, camera=None, seed=0, reach_check=True) -> [Burst]      feed() with reach()
      take(player, frame, item="cooked_chicken", hold_at=None, close_at=None) -> dict    the chest: arm swing ON
                                           frame (use), lid opens (12 frames), the item in his right hand from
                                           hold_at (default frame + 14), lid shut from close_at (default + 20)

  CHICKENS
  make_chicken(name, baby=False, variant="temperate"|"warm"|"cold", collection=None) -> animals.Chicken
  add_chicken(st, name, baby=False, variant="temperate")
      engine.animals' own rig with the variant's texture (ChickenVariants: temperate and warm use the NORMAL model,
      cold's adult has its own ColdChickenModel, not built: a cold ADULT raises; a cold chick is fine).
  grow_up(chick, adult, frame, since=None) -> frame
                                           AgeableMob.setAge crossing 0: on `frame` the chick is gone and the adult
                                           (a separate Animal, built beforehand; hidden from `since`, default the
                                           film's start) stands on its spot with its yaw. No particles, no scaling:
                                           instant. Under a lava ceiling it burns ONE TICK LATER (AgeableMob.aiStep
                                           runs LivingEntity.aiStep - applyEffectsFromBlocks, with the baby's box -
                                           before it ages): cook(adult, next_tick(frame)); it stands upright and
                                           unburnt on the frames between (frame, frame + 1). Growing to poof: 26
                                           frames (2 + 24).
  next_tick(frame, ticks=1) -> frame       the first frame that shows the game `ticks` ticks later (frame + 2 for 1)
  feed(player, chick, frame, camera=None, seed=0, glow=None, reach=None) -> [Burst]
      Animal.mobInteract on a baby with chicken food: the player's arm swings (fx.arm_swings: the use swing) and 10
      happy_villager sparkles follow, one every 4 ticks from the next tick (AgeableMob.aiStep forcedAgeTimer 40; in
      26.3 the server sends them, ServerLevel.sendParticles, count 1, no spread), at getRandomX(1), getRandomY()
      + 0.5. Under the lava ceiling their centres are inside the lava block (0.0-0.4 over its underside): most are
      hidden by its faces, but a sparkle quad is 0.1-0.44 wide, so about 3 in 10 show their LOWER TIPS under the
      ceiling (the self-test's feed: 4 of 10), and a chick at the front of the slot (v 0.22) puts about 1 in 8
      into the sign row, in front of the lava's face, whole. All as in the game. The seeds in his hand:
      animals.hand_item(player, "wheat_seeds", f0, f1). reach = a Cooker.reach() dict (Cooker.feed passes it):
      raises ValueError when the game would not let him reach. From a window anchor he reaches EVERY chick on the
      two slabs beside the gap (front, middle and back: 1.67-2.18 from his eye), none on the slabs beyond.

  FIRE, DEATH AND THE COOKED DROP
  burn(target, frame_start, frame_end, camera=None, size=None) -> Flames
      The fire overlay of a burning entity (FlameFeatureRenderer.prepare): quads of block/fire_0 and fire_1
      (alternating, every other pair mirrored), each 1.4 s tall, 0.9 x narrower and 0.45 s higher than the last,
      s = box width x 1.4, while the box height is not covered; upright, turned to the camera about the vertical
      only, (0.3 - int(h) 0.02) s toward the camera and 0.03 s further back each; one sprite image per tick (the
      game's atlas animation). They follow the entity's POSITION, not its death tip. Full-bright (block light 15).
      A chicken (0.4 x 0.7): 3 quads 0.56 / 0.504 / 0.454 wide, top 1.288 above its feet. Rendered while the
      target is (Stage per-shot visibility included). Flames.objects / .quads / .rekey().
  cook(adult, frame, camera=None, feathers=0, seed=0, hopper=None, ceiling=None, village=None, stage=None,
       shot=None) -> dict
      The lava tick: LAVA_IGNITE (15 s of fire) and lavaHurt 4 against a chicken's 4 health: red, flames, the tip-
      over and the poof at frame + 24 (Animal.die, no knock-back: damage_type lava is in no_knockback), and the loot
      of entities/chicken on that tick: `feathers` feathers (the game: 0, 1 or 2, a third each) THEN one
      cooked_chicken (furnace_smelt: it died on fire). An idle `hopper` under the slab takes the first drop on that
      tick, unseen (block entities tick after entities). Every other drop pops up (ItemEntity toss), touches the
      lava within 2 ticks, catches fire and is gone a tick later (ItemEntity health 5, lava 4 a tick): drawn for
      those ticks, burning. feathers=0 (Gary): the cooked chicken goes straight into the hopper, NOTHING is seen at
      his feet. Returns dict(frame, gone, flames, drops [(item, DroppedItem | None, taken)], chest_gets [ids],
      burnt [ids]).

  PARTICLES
  item_burst(item_id, frame, points, velocities, camera=None, village=None, glow=0.0, seed=0) -> fx.Burst
      The ITEM particle (BreakingItemParticle): start velocity = Particle's random one x 0.1 + the given one,
      gravity 0.04 a tick, friction 0.98, lifetime 4-40 ticks, 0.1-0.2 wide, a 4 x 4 texel window of the item's
      sprite at full colour (not the block crumbs' 0.6), colliding with the village's blocks.
  smoke_puff(point, direction, frame, camera=None, seed=0, village=None) -> fx.Burst
      LevelEventHandler.shootParticles (level event 2000, a dispenser that fires): 10 SMOKE particles in a line
      0.5 wide, 0.11 out of the face, at 0.01-0.21 blocks a tick along it; dark grey (0-0.3), generic_7 .. _0.
  eat_crumbs(player, frame_start, item="cooked_chicken", camera=None, village=None, seed=0, glow=0.2) -> [Burst]
      Consumable (1.6 s = 32 ticks): 5 item particles at use ticks 8, 12, 16, 20, 24, 28 and 16 when the last bite
      is taken (tick 32), from 0.6 in front of his eyes and 0.3-0.9 below them (LivingEntity.spawnItemParticles).
  consume(player, frame_start, item="cooked_chicken", camera=None, village=None, seed=0) -> dict(bursts, last_bite,
      empty)      the whole eating: players' eat gesture, eat_crumbs, and the hand empty from the frame after the
                  last bite (frame_start + 39): the item is used up. Use it rather than eat() + eat_crumbs().

  THE FARMER (Steve with a short beard)
  beard_cells(style="short") -> {"base": [(u, v)], ...}   beard_sheet(style="short", seed=7, layer="base") -> sheet
  make_farmer(name="farmer", style="short", layer="base", seed=7, collection=None) -> players.Player
  add_farmer(st, name="farmer", **kw) -> players.Player   (st.cast[name], Player.film = st.film)
      The game's Steve (entity/player/wide/steve.png, both layers composited exactly as engine.players does it)
      with an original short beard in his own hair browns (texels (8, 8), (9, 8), (10, 8), (8, 9), (1, 8), (5, 8)
      of his sheet): the chin row and the jaw ends of the face, the jaw rows of both sides next to the face, and
      the chin half of the head's underside (its v = 5-7 rows: v 7 is the edge at the face, where steve.png's own
      goatee runs on). His mouth (774235, with the dark corners 492510 / 421d0a), eyes, nose, hair, shirt and
      trousers are untouched. layer="overlay" puts the beard on the hat layer instead (0.5 px proud, a raised
      beard), "both" on both. Built in memory through players' own factory steps (players.py has no sheet hook);
      the material is "cast_player_steve_beard_...": tools.palette_check treats him as Steve. style="stubble":
      only the chin row and the outer jaw texels, in the face's own darkest browns.

  THE SIGN
  sign_text(where, cell, facing="south", lines=("", "Lava", "Chicken", ""), name=None, frame=None) -> Object
      The text on a STANDING oak sign (engine.blocks draws the board): StandingSignRenderer's text transform
      (translate 0.5, turn, TEXT_OFFSET (0, 1/3, 0.0467), 1/96 block per font pixel), 4 lines 10 font px apart
      centred on the board, black (AbstractSignRenderer.getDarkColor of black), the game's font (engine.captions),
      lit like the board. A quad 0.005 in front of the board. frame=f: it appears on f (the farmer writes it).

  Constants: TICK, HOPPER_BOWL, SUCK, SLAB_TOP, CHICK_BOX, HEN_BOX, EGG_* , DISPENSE_*, DISPENSER_DELAY_TICKS,
  HATCH_CHANCE, QUAD_CHANCE, BABY_TICKS, FEED_FRACTION, FEED_SPARKLES, EGG_TICKS, HOPPER_TICKS, LAVA_DAMAGE,
  CHICKEN_HEALTH, ITEM_HEALTH, IGNITE_SECONDS, FLAME, EAT_TICKS, CRUMB_TICKS, CRUMBS_PER, REACH, CEILING_WATTS,
  FRONT_WATTS, FACTS (one line each with its class).

USING IT IN A FILM (st = films.lookdev.Stage, s = st.shot(...), v = the Village; the set film owns the barn, the
room, the ladder and the earth; this module owns the machine)
    from engine import chickenfarm as CF
    def hook(b):
        ...the barn, the room in front of the slot, the earth around it (b.w.fill), b.show_undersides(...)
        CF.cut(b, "lc_ground", cells_over_the_room)              # the crane's see-through soil
        CF.cooker(b, dispenser=(-22, -18, -4), facing="east", front="south", length=4, tube=3)   # LAST
    v = village.build_village(scene, seed=1, edit=hook)
    ck = CF.finish(v); ck.register(st)
    gary = CF.add_chicken(st, "gary", baby=True, variant="warm")
    gary_big = CF.add_chicken(st, "gary_big", variant="warm")
    me = CF.add_chicken(st, "me", baby=True); farmer = CF.add_farmer(st, "farmer")
    # beat 5: the egg, from the room through the glass (a shot from behind the slot: ck.from_behind(st, s), never the
    # film's first shot; the egg then flies right to left)
    gary.place(f0, ck.anchors["cooker_chick_1_back"], ck.yaws["cooker_chick_1_back"])
    r = ck.fire(f0 + 10, chick=me, others=[gary], camera=s, stage=st, shot=s)   # egg, smoke, crumbs, the chick
    st.use(s, gary, me, ck.lava, ck.chest)
    # beats 10-11: Gary grows up and cooks one tick later (camera locked: the snap is the only change); turned to face
    # the room he tips along the slot, never into the back wall
    gary.place(f1, ck.anchors["cooker_chick_1"], ck.tip_yaw("end"))
    g = CF.grow_up(gary, gary_big, f); c = ck.cook(gary_big, CF.next_tick(g), camera=s)   # feathers=0: nothing drops
    # beats 12-13: the chest and the "hug"
    t = ck.take(farmer, g)                                   # beat 12: the drumstick in his hanging hand
    e = CF.consume(farmer, t["hold"] + 30, camera=s)         # beats 13-15: to the mouth, crumbs, last bite, hand empty
    fx.stop_particles(next_shot.frame_start)                     # at every cut that jumps in time
    st.use(s2, farmer, ck.chest, ck.lava)

WHAT THE GAME DOES (read from the 26.3 classes; FACTS has the short list)
  - Chicken.aiStep: an adult lays every 6000 + nextInt(6000) ticks from gameplay/chicken_lay (egg; brown_egg for
    the warm variant): spawnAtLocation at its feet, ItemEntity toss (+-0.1, 0.2, +-0.1). Hopper.SUCK_AABB =
    column(16, 11, 32): a hen in a bowl lays INTO the suck box; HopperBlockEntity takes ONE item entity, then waits
    MOVE_ITEM_SPEED 8 ticks; block entities tick after entities: an idle hopper takes the egg on its spawn tick.
  - DispenserBlock: fires TRIGGER_DURATION 4 ticks after its power rises. ProjectileDispenseBehavior + EggItem's
    default ProjectileItem.DispenseConfig: position = DispenserBlock.getDispensePosition(0.7, (0, 0.1, 0)), power
    1.1, uncertainty 6.0 -> Projectile.getMovementToShoot: (normalize(facing) + triangle(0, 0.0172275 x 6) per
    axis) x 1.1. DefaultDispenseItemBehavior.playAnimation: level event 2000 (smoke). ThrowableProjectile.tick:
    gravity 0.03, x 0.99, then a ray from the entity's position along the movement (ClipContext COLLIDER, fluids
    NONE: lava does not stop it); ProjectileUtil.computeMargin = clamp((tickCount - 2) / 20, 0, 0.3) around the
    entities it can hit (tickCount is already k on flight tick k: Entity.commonTick adds 1 before
    ServerLevel.tickNonPassenger calls tick(); tick 4: 0.1). ThrownEgg: onHitEntity hurt 0; onHit: nextInt(8) == 0
    -> 1 chick (nextInt(32) == 0 -> 4), setAge(-24000), snapTo the egg's position and yRot (so it faces where the egg
    came from), then fudgePositionAfterSizeChange(ZERO_SIZED): CollisionGetter.findFreePosition puts the chick's
    CENTRE as close to the egg point as the block collisions (inflated by half the chick) allow, within a box of
    the chick's own size around it; none -> no chick and the loop stops. Entity event 3 = 8 ITEM particles,
    velocity (r - 0.5) x 0.08.
  - ThrowableProjectile.shouldRenderAtSqrDistance: hidden while tickCount < 2 within 3.5 blocks of the camera.
    ThrownItemRenderer: the item, GROUND display (item/generated: up 2/16, x 0.5), turned to face the camera.
  - AgeableMob: babies start at -24000 (one game day); setAge crossing 0 swaps the model the next frame. aiStep
    runs PathfinderMob / LivingEntity.aiStep (travel, then applyEffectsFromBlocks: LAVA_IGNITE, lavaHurt) BEFORE it
    ages: the tick the age crosses 0 met the lava with the baby's 0.9-high box; the grown box meets it next tick.
    Animal.mobInteract (baby + chicken_food): ageUp(getSpeedUpSecondsWhenFeeding(-age) = a tenth of what is left,
    forced): forcedAgeTimer 40, and AgeableMob.aiStep on the server sends one HAPPY_VILLAGER every 4 ticks
    (ServerLevel.sendParticles, count 1, no spread or speed) at getRandomX(1), getRandomY() + 0.5.
    Attributes.ENTITY_INTERACTION_RANGE 3.0; the pick ray stops at block OUTLINES (SignBlock.SHAPE =
    column(8, 0, 16): the post, not the board), never at fluids.
  - LavaFluid / Entity.lavaIgnite (15 s) then lavaHurt (4): a chicken (MAX_HEALTH 4) dies on fire; damage type
    lava is in #no_knockback. Loot table entities/chicken: feather x uniform(0, 2), then chicken with
    furnace_smelt when is_on_fire. LivingEntity.tickDeath: 20 ticks, then event 60 (20 poof). ItemEntity health 5.
  - FlameFeatureRenderer.prepare (numbers in burn()), cut-out-cull, LightCoordsUtil.withBlock(..., 15).
  - Consumable: consume_seconds 1.6 default; shouldEmitParticlesAndSounds: after int(32 x 0.21875) = 7 ticks and
    every 4; emitParticlesAndSounds(5); onConsume emits 16. LivingEntity.spawnItemParticles: eye + rot((r - 0.5)
    x 0.3, -r x 0.6 - 0.3, 0.6), velocity rot((r - 0.5) x 0.1, r x 0.1 + 0.1, 0) + (0, 0.05, 0).
  - StandingSignRenderer.textTransformation / AbstractSignRenderer.submitSignText (10 px lines, 4 lines centred).
  - LevelEventHandler.shootParticles; SmokeParticle = BaseAshSmokeParticle(0.1 x the random start, + given,
    colour random x 0.3, quad x 0.75, lifetime 8 / (r x 0.8 + 0.2), gravity -0.1, friction 0.96).
  - ChickenVariants: temperate and warm NORMAL models (chicken_warm.png / chicken_warm_baby.png), cold COLD.

MEASURED (self-test `$BPY -m engine.chickenfarm`: 55 numeric checks; proof stills out/test/chickenfarm_*.png at
540 x 960, 16 spp, through films.lookdev.Stage, each looked at)
  - Box heights (local, slab cell bottom = 0): chick top 0.9 (clear of the lava at 1.0), grown chicken 1.2 (0.2 in
    it), a chick in a hopper bowl 1.0875 (in it: the brief's design kills chicks).
  - Egg flight, no spread: a 2-long slot -> the end wall in tick 2 at z 0.531; length 3 or 4 -> the FLOOR at
    local u 3.50 (2.50 past the dispenser's face) in tick 3. Length 4 (the story's slot): 20-21 % of the game's
    eggs reach the end wall (z 0.50-0.75); the hero spread sz 0.0525 hits it at z 0.56 in tick 4 (frame + 5).
  - Hatching (hatch_spot, the game's fudgePositionAfterSizeChange): the hero egg's newborn stands ON the slab (feet
    0.50, top 0.90) from the hit frame, 0.15 off the wall; the highest wall hit of the game's spread (sz 0.1, z
    0.74) gives feet 0.54, top 0.94, and a 0.04 drop. 3000 game spreads: no newborn's top above 0.94; no egg of
    the game hatches a chick into the lava in this slot.
  - Margin: on flight tick 4 an egg breaks on a chick whose centre is 0.23 off its line (margin 0.1); the _front /
    _back anchors (0.28 off) stay clear.
  - lay(): busy since one tick before, the egg is drawn 9 frames (7 ticks), rising 0.38, taken in the air.
  - Growing and burning: grow_up on frame f, the lava tick on next_tick(f) = f + 2, gone (poof) on f + 26.
  - The cooked drop (feathers 1): its box top passes the lava's underside on tick 2, it is gone on tick 3. Its
    SPRITE is drawn 0.31-0.51 above its entity position (ItemEntityRenderer hover + bob, engine.mobs): on the
    death tick it is already half inside the lava and behind the hen's own flames (0.16 toward the camera).
  - reach(): from <name>_window_<u> (0.4 off the glass, between two posts) a chick at the back of the slot behind
    the gap is in reach (2.15); one step further back the glass stops the pick ray to a chick right behind it.
  - Feeding: 4 of the self-test's 10 sparkle quads reach under the lava's underside (their lower tips show).
  - Lights (palette_check, default bounce=False): lit stone G/R 0.96 (room, through the glass), 0.97 (below,
    inside the slot), 0.96 (hatch, from behind with the back fill), 0.97 (burn); bounce=True 0.85 (below_bounce:
    fails, salmon). The farmer in daylight: shirt hue 179-180, trousers min channel 51-54; eating under the lava
    light: shirt hue 175, trousers 38; feeding from the slot: shirt 174, trousers 66 (all pass). The glass border
    (texture 208,234,233 / 139,193,205) renders about (150,160,140) on the top bar and (105-122,139-144,132) on the
    side bars, 0.5-0.6 of its texture (level 12); before the glass light it was (31-94, 43-99, 41-90). With the
    plain #FFD88C tint: stone 0.80-0.89, shirt 168 (fail).
  - Egg motion: at 0.9 block a frame the 0.5-frame shutter smears the egg into a faint haze (measured on a
    still); streak=False (default) draws it crisp.
  - Proof stills: room (from the room at chick height: the sign row with "Lava / Chicken", the lava glowing
    between the posts, the orange underside over three chicks, ONE pale glass border per block, the chest sunk in
    the floor; no black texels), below (inside the slot from the end cutaway: the ceiling fills the top half,
    neutral stone, yellow chicks), below_bounce (the same with bounce=True: a salmon slab), fire (down the slot
    from the end wall: the egg in flight between the chicks parked off its line), hatch (from behind with
    from_behind(): the newborn on the slab at the end wall, facing back, an egg crumb at its feet, the slab and
    hopper backs lit grey, no black), burn (Gary's adult, turned with tip_yaw("end"), tipping along the slot, red,
    the fire overlay where he stood), drop (the hen with a feather in her loot: flames and the tipping body; the
    cooked chicken itself is not seen), eat (the bearded farmer three-quarter, drumstick at his mouth, crumbs),
    feed (beat 8's camera, see CAMERAS: his bearded face through the glass under the lava's edge, the seeds in his
    hand, a sign post at the side), farmer (close / medium / wide at phone size 360 x 640: Steve at once, a short
    dark-brown beard on jaw and chin, mouth showing).

CAMERAS THAT WORK (proof set: dispenser at the origin facing east, front south; local u, v, z)
  - The farmer's face from the chicks' side (beat 8): INSIDE the slot, in its FRONT half, at slab height (u 3.25,
    v 0.45, z 0.56), 24 mm f/5.6, looking up and out at his face at the window (target z 1.5): the lava's front
    edge (z 1.0 at v 0) hides everything at his face plane above z 2.1 from there, so his head is whole, seen
    through the glass with its top bar ABOVE his head; keep the lens off the window's centre (u 3.0 is the seam
    between two glass blocks: a double border bar) by 0.2-0.3. From the back half of the slot the edge cuts him at
    the chest; from v 0.22 (a front anchor) it clears up to z 3. Chicks at the glass beside the lens are out of a
    tall frame.
  - Down the slot from inside the end wall (see_through <name>_end) 18-24 mm at z 0.66-0.74: the ceiling straight
    over the chicks (below, fire). Beat 19's profile: 50 mm f/2.8 from (5.35, 0.5, 0.74) in the end column at the
    chick on slab 3 (1.85 away), turned 25 degrees from facing the glass toward the lens: both eyes, both legs, the
    lava's underside right over its back with no glass in between, no shadow on its side (verified still
    out/test/chickenfarm_v_profile.png, scratchpad lc/verify_beats.py).
  - From the room at chick height z 0.62, 24 mm, 3.5 in front of the glass: sign row, lava between the posts,
    chicks, chest (room). The east sign's "Lava / Chicken" is legible from here: keep it out of frame or soft in
    every shot before the reveal.
  - Through the glass at slab height, 35-50 mm, for the burn (the hen turned with tip_yaw: she tips along the slot).
  - From behind (from_behind) 30 mm at z 0.7 in the back cutaway: the end wall and the newborn (hatch). Screen
    direction is mirrored there (dispenser on the right).
  - The farmer eating: 45 mm three-quarter front from his left, he faces the slot (the lava's front light is his
    key). Seen from INSIDE the slot (the chest, beat 12): only the glass's slot-side top bar (z 0.94-1.0 at v 0)
    is drawn now (the room-side one is a culled back face); from the slot's front half, low, it runs above the
    head of a farmer at the chest stand. Before the culling the room-side bar (at v -1) crossed his eyes. Verified
    (out/test/chickenfarm_v_take.png): 24 mm f/4 from (4.78, 0.42, 0.58) aimed at (4.62, -2.6, 1.15), focus on the
    hanging hand: his bearded face whole at y 37-45 %, the bar along the top of the frame under the lava's edge,
    the drumstick sharp in his right hand (frame-left), the sign post off his face, the end wall soft at the left.
    Seen from inside the slot looking out, east is on the LEFT and the dispenser end on the right.

NOT THE GAME (film choices)
  - The lava lights: an area light under the lava's underside facing down onto the slot (fixtures.lava_light only
    faces up; shadowless), one in the plane of its front face toward the room, a weak one on the sign boards'
    fronts and one on the glass row's room faces (the game lights a face by the cell in front of it), at
    CEILING_WATTS / FRONT_WATTS / BOARD_WATTS / GLASS_WATTS per block, in the game's block-light colour AT THE
    LEVEL each stands in for (block_light_color: 14 under the lava, 13 in the room at the sign row, 12 in front of
    the glass: #FFD88C mixed toward white as lightmap.fsh does; color= overrides). With the plain tint #FFD88C
    (fixtures' default) lit stone measured G/R 0.80-0.89 and Steve's shirt hue 168: palette_check failed. The back
    fill (BACK_WATTS per block, level 13) stands in for the light the back cutaway's cells would have if they were
    air; it is on only in from_behind() shots.
  - The hero egg is ONE of the game's eggs (its spread is inside the game's range) chosen to reach the end wall;
    most of the game's eggs in a 4-long slot break on the floor.
  - Smoke and item particles are drawn with a small self-light (glow) so that they read in the dark slot.
  - A newborn left above the slab (an egg above z 0.7) "falls" with engine.animals' fall; the drop is 0-0.05.
  - Glass faces against slabs, the hopper and the sign post are moved 0.002 into the glass block (bug 1), the glass
    culls its back faces (a Backfacing -> Transparent copy of the block material: Cycles draws both sides) and is
    invisible to shadow and diffuse rays (its slot-side face shadowed the slab fronts 0.002 behind it into a black
    mirror of its texels; the game draws no shadows from block light).
  - Four chicks of one egg get small made-up offsets (the game stacks them and Entity.push separates them).

GOTCHAS
  - cooker() LAST in the hook; cut() before it for cells that touch the glass or the lava. Never open a film on a
    see-through shot (films/lookdev.py Stage.see_through re-keys the cutaway on the film's first frame).
  - Shots from behind the slot: ck.from_behind(st, s), not st.see_through(s, "<name>_back") (no back fill: the
    lower third black). Prefer the room side through the glass where the story allows: it keeps the dispenser on
    the left and needs no cheat.
  - Chicks in the slot must stand OFF the egg's line (anchors _front / _back) while an egg flies: the middle of the
    slot is its line, and an egg that meets a chick breaks on it (from tick 4 on, anything 0.25 or less off it).
  - fire()'s chick is HIDDEN from the start of `shot` (or, without shot=, from the film's start) to the hit frame:
    it does not exist before it hatches. place() it again only after.
  - grow_up(): the adult is hidden before `frame` (also any earlier place()); cook() it on next_tick(frame). A
    dying chicken tips to its LEFT: turn the chick with tip_yaw("end") or tip_yaw("dispenser") before it grows, or
    a body that tips into the back wall shows from behind as an unlit silhouette (cook / from_behind refuse it).
  - Particles outlive cuts: fx.stop_particles(first frame) at a cut that jumps in time.
  - The cooked chicken is never seen at the chicks' feet (feathers=0); "back, smaller, tan" is the chest: take()
    puts it in his hanging right hand (a third-person player does not hold items up).
  - Feeding through the glass is impossible (reach); over the glass through the sign row it is possible within 3
    blocks of the eye (Cooker.reach): every chick on the two slabs beside the window. Most sparkles are inside the
    lava; about a third show their lower tips under it.
  - Eating is 1.6 s (32 ticks): eat_crumbs puts 5 crumbs at use ticks 8-28 and the 16 of the last bite at tick 32.
  - The farmer's beard is in the base layer: a hat (equip helmet) hides nothing of it, an overlay beard would be
    hidden by a helmet.

SELF-TEST
    $BPY -m engine.chickenfarm                    numbers only (about 3 s): box heights, the machine, lights and
                                                  glass flags, egg flight, hero spread, hatch placement and the
                                                  game's spreads, margin, loot, flame quads, grow_up and the lava
                                                  tick, tip side and from_behind, crumb timing, item_burst ranges,
                                                  sparkles under the ceiling, the beard keeps every other texel of
                                                  steve.png, no flammable block next to the lava, the glass nudge,
                                                  lay(), reach.
    $BPY -m engine.chickenfarm stills NAME ...    proof stills out/test/chickenfarm_<name>.png at 540x960, 16 spp,
                                                  2 threads (at most 3 per call under `timeout 290`), built through
                                                  films.lookdev.Stage on a stand-alone set (fixtures.site) under
                                                  Two Apples' "under" sky: room (from the room, the side) below
                                                  (inside the slot, the ceiling) fire (the egg in flight, smoke)
                                                  hatch (from behind: the burst and the newborn) burn (a grown
                                                  chicken burning) drop (feathers=1: the drop is not seen) eat (the
                                                  farmer eating, crumbs) feed (beat 8's camera) below_bounce
                                                  (cooker(bounce=True)); farmer (golden sky: the face at three
                                                  sizes, shown at phone size).
    $BPY -m engine.chickenfarm palette NAME ...   tools.palette_check on stills already rendered (no rendering).
    $BPY -m tools.check_chickenfarm               engine.stamp on the proof film (no rendering, about 10 s): the egg,
                                                  the back fill, the one upright tick before the flames change the
                                                  fingerprints of exactly their frames; order- and process-stable.
"""
import math

import bpy
import numpy as np
from mathutils import Matrix, Vector

from . import animals
from . import blocks as _blocks
from . import characters as ch
from . import fixtures
from . import fx
from . import mcassets as mc
from . import mobs
from . import players
from . import shots

FPS = 24
TICK = FPS / 20.0                    # film frames per game tick

# ---- HopperBlock / Hopper.SUCK_AABB / SlabBlock / EntityTypes
HOPPER_BOWL = fixtures.HOPPER_BOWL_FLOOR     # 11/16: the bowl's floor (models/block/hopper.json, HopperBlock shape)
SUCK = fixtures.HOPPER_SUCK                  # (11/16, 2.0): Hopper.SUCK_AABB = Block.column(16, 11, 32)
SLAB_TOP = 0.5                               # a bottom slab's top
CHICK_BOX = animals.CHICK_SIZE               # Chicken.BABY_DIMENSIONS scalable(0.3, 0.4)
HEN_BOX = animals.CHICKEN_SIZE               # EntityTypes.CHICKEN sized(0.4, 0.7)
ITEM_BOX = fixtures.ITEM_SIZE                # EntityTypes.ITEM sized(0.25, 0.25)
EGG_BOX = 0.25                               # EntityTypes.EGG sized(0.25, 0.25)
# ---- ProjectileItem.DispenseConfig defaults, DispenserBlock, Projectile, ThrowableProjectile, ThrownEgg
EGG_POWER, EGG_UNCERTAINTY = 1.1, 6.0
EGG_SPREAD = 0.0172275 * EGG_UNCERTAINTY     # Projectile.getMovementToShoot: triangle(0, 0.0172275 x uncertainty)
EGG_GRAVITY, EGG_DRAG = 0.03, 0.99           # ThrowableProjectile.getDefaultGravity / getAirDrag
DISPENSE_OFFSET, DISPENSE_LIFT = 0.7, 0.1    # DispenserBlock.getDispensePosition(source, 0.7, (0, 0.1, 0))
DISPENSER_DELAY_TICKS = 4                    # DispenserBlock.TRIGGER_DURATION
NEAR_HIDE = (2, 3.5)                         # shouldRenderAtSqrDistance: tickCount < 2 and d^2 < 12.25
MARGIN = (2, 20.0, 0.3)                      # ProjectileUtil.computeMargin: clamp((tickCount - 2) / 20, 0, 0.3); on
#                                              flight tick k tickCount is already k (Entity.commonTick adds 1 before
#                                              ServerLevel.tickNonPassenger calls tick()): margin (k - 2) / 20
HATCH_CHANCE, QUAD_CHANCE = 1.0 / 8.0, 1.0 / 32.0    # ThrownEgg.onHit: nextInt(8) == 0, then nextInt(32) == 0 -> 4
EGG_BURST = (8, 0.08)                        # ThrownEgg.handleEntityEvent(3): 8 ITEM particles, (r - 0.5) x 0.08
# ---- AgeableMob, Animal
BABY_TICKS = 24000                           # AgeableMob.BABY_START_AGE -24000 (ThrownEgg: setAge(-24000))
FEED_FRACTION = 0.1                          # getSpeedUpSecondsWhenFeeding: (ticks left / 20) x 0.1 seconds
FEED_SPARKLES = (40, 4)                      # ageUp(forced): forcedAgeTimer 40; aiStep: a particle when % 4 == 0
FEED_LIFT = 0.5                              # ... at getRandomY() + 0.5 (fx.emit lifts by 1.0: we pass feet - 0.5)
EGG_TICKS = animals.EGG_TICKS                # Chicken: eggTime = nextInt(6000) + 6000
HOPPER_TICKS = fixtures.HOPPER_COOLDOWN_TICKS    # HopperBlockEntity.MOVE_ITEM_SPEED 8
# ---- LavaFluid, Entity, Chicken, ItemEntity, LivingEntity
LAVA_DAMAGE, CHICKEN_HEALTH, ITEM_HEALTH = 4.0, 4.0, 5     # Entity.lavaHurt 4; Chicken MAX_HEALTH 4; ItemEntity 5
IGNITE_SECONDS = 15                          # Entity.lavaIgnite: igniteForSeconds(15)
ITEM_TOSS = (0.1, 0.2)                       # ItemEntity(level, x, y, z, stack): (r x 0.2 - 0.1, 0.2, r x 0.2 - 0.1)
ITEM_GRAVITY, ITEM_DRAG = fixtures.ITEM_GRAVITY, fixtures.ITEM_DRAG
# ---- FlameFeatureRenderer.prepare: width x 1.4, height 1.4, step up 0.45, x 0.9 narrower, 0.03 back, offset 0.3 -
#      int(h) x 0.02 toward the camera
FLAME = (1.4, 0.45, 0.9, 0.03, 0.3, 0.02)
FLAME_SPRITES = ("block/fire_0", "block/fire_1")
FLAME_EMISSION = 1.2                         # this module's choice: full-bright like fixtures' lava (1.3)
# ---- Consumable, LivingEntity.spawnItemParticles
EAT_TICKS = 32                               # Consumable consume_seconds 1.6 (cooked chicken: the default)
CRUMB_TICKS = (8, 12, 16, 20, 24, 28)        # shouldEmitParticlesAndSounds: elapsed > int(32 x 0.21875), % 4 == 0
CRUMBS_PER = (5, 16)                         # triggerItemUseEffects: 5; onConsume: emitParticlesAndSounds(16)
# ---- Player
REACH = 3.0                                  # Attributes.ENTITY_INTERACTION_RANGE
EYE = 1.62                                   # Player standing eye height
# ---- BreakingItemParticle / Particle / SingleQuadParticle
ITEM_PARTICLE_GRAVITY, ITEM_PARTICLE_FRICTION = 0.04, 0.98     # gravity 1.0 x 0.04 a tick; Particle friction 0.98
# ---- LevelEventHandler.shootParticles (event 2000), SmokeParticle / BaseAshSmokeParticle, particles/smoke.json
SMOKE = dict(count=10, out=0.61, spread=0.5, speed=(0.01, 0.2), jitter=0.01, scale=0.1, colour=0.3, life=8,
             gravity=-0.1, friction=0.96, quad=0.75)
SMOKE_SPRITES = tuple("generic_%d" % i for i in range(7, -1, -1))
# ---- StandingSignRenderer / AbstractSignRenderer
SIGN_TEXT_OFFSET = (0.0, 1.0 / 3.0, 0.046666667)
SIGN_TEXT_SCALE = 1.0 / 96.0                 # 0.010416667 block per font pixel
SIGN_LINE = 10                               # getTextLineHeight
SIGN_ROTATION = {"south": 0, "west": 4, "north": 8, "east": 12}     # standing sign 'rotation' (x 22.5 degrees)
# ---- this module's light (see NOT THE GAME)
CEILING_WATTS = 12.0                         # per block of the slot: the down light under the lava (40, fixtures'
#                                              value for an up-facing pool, burnt the slab top white half a block under)
FRONT_WATTS = 30.0                           # per block: the lava's front between the sign posts, toward the room
BOARD_WATTS = 6.0                            # per block: the sign boards' fronts (the game lights a face by the cell in
#                                              front of it: level 13-14 next to lava; the front light only reaches
#                                              the boards' backs)
GLASS_WATTS = 1.5                            # per block: the glass row's room-facing faces (and the slab fronts seen
#                                              through them): the room cell in front of the glass is at level 12; the
#                                              front light stands in the lava's front plane, above and behind them
BACK_WATTS = 5.0                             # per block: the back fill (Cooker.from_behind only): the faces the back
#                                              cutaway reveals (slab, hopper and floor backs) at the level the empty
#                                              cells behind them would have (13)
GLASS_NUDGE = 0.002                          # glass faces against partial neighbours move this far in (bug 1)
LIGHT_LEVELS = dict(down=14, front=13, boards=13, glass=12, back=13)   # the game's block light the module's lights
#                                              stand in for: the slot under the lava (14), the room cells in front of
#                                              it (13 at the sign row, 12 at the glass), the cells behind the slot (13)


def block_light_color(level, tint=fixtures.LAVA_LIGHT_COLOR):
    """The colour of the game's block light at `level` (0..15): lightmap.fsh mixes the tint (#FFD88C) toward white
    by 0.9 (2 l - 1)^2, l = level / 15 (fixtures transcribed it): level 14 = (1, 0.95, 0.85), 13 = (1, 0.92, 0.77)."""
    lv = max(0.0, min(1.0, float(level) / 15.0))
    k = 0.9 * (2.0 * lv - 1.0) ** 2 if lv > 0.5 else 0.0
    return tuple(c + (1.0 - c) * k for c in tint)
FLAMMABLE = ("_planks", "_log", "_wood", "_wool", "_fence", "_fence_gate", "_sign", "_stairs", "_slab", "chest",
             "hay_block", "bookshelf", "_leaves", "barrel", "composter", "_carpet", "crafting_table", "ladder")

FACTS = {
    "farm": "bottom slab on a hopper, lava directly above: chick top 0.9 (Chicken.BABY_DIMENSIONS 0.3 x 0.4), grown 1.2",
    "bowl": "a chick in a hopper's bowl (HopperBlock floor 11/16) reaches 1.0875: in the lava cell above, it burns",
    "laying": "Chicken.aiStep: every 6000 + nextInt(6000) ticks, gameplay/chicken_lay (warm: brown_egg), spawnAtLocation",
    "hopper": "Hopper.SUCK_AABB column(16, 11, 32); one item entity, then MOVE_ITEM_SPEED 8 ticks; block entities tick last",
    "dispenser": "TRIGGER_DURATION 4; getDispensePosition(0.7, (0, 0.1, 0)); power 1.1, uncertainty 6; level event 2000",
    "flight": "ThrowableProjectile.tick: gravity 0.03, x 0.99, ray (COLLIDER, fluids NONE); margin clamp((k - 2) / 20, 0, 0.3) on tick k",
    "egg": "ThrownEgg: 1 in 8 hatches (1 in 32 of those: four), age -24000, egg's yRot; event 3 = 8 ITEM particles",
    "hatch": "fudgePositionAfterSizeChange: the chick's centre at the egg point, out of block boxes: feet max(0.5, z - 0.2)",
    "growing": "AgeableMob: -24000 ticks = one day; seeds take a tenth of what is left; 10 sparkles at getRandomY() + 0.5",
    "grown": "AgeableMob.aiStep: block effects (lava) run before the age step: a grown chicken burns the NEXT tick",
    "lava": "LavaFluid: lavaIgnite 15 s, then lavaHurt 4 vs Chicken MAX_HEALTH 4; damage_type lava in #no_knockback",
    "loot": "entities/chicken: feather x 0-2, then chicken with furnace_smelt when is_on_fire -> cooked_chicken",
    "death": "LivingEntity.tickDeath: 20 ticks, then event 60: 20 poof particles",
    "item": "ItemEntity: 0.25 x 0.25, toss (+-0.1, 0.2, +-0.1), gravity 0.04, x 0.98, health 5",
    "flames": "FlameFeatureRenderer: quads 1.4 s tall, x 0.9 narrower, 0.45 s higher, while the box height is uncovered",
    "eating": "Consumable 1.6 s: 5 ITEM particles every 4 ticks after tick 7, 16 at the end (spawnItemParticles)",
    "reach": "ENTITY_INTERACTION_RANGE 3.0 from the eye; the pick ray stops at outlines (sign = 8-px post), not fluids",
    "sign": "StandingSignRenderer: 1/96 block per font px, TEXT_OFFSET (0, 1/3, 0.0467), 4 lines of 10 px, black",
    "variants": "ChickenVariants: temperate / warm NORMAL model (AdultChickenModel / BabyChickenModel), cold: COLD",
}

_HDIR = {"east": (1, 0), "west": (-1, 0), "north": (0, 1), "south": (0, -1)}
_OPP = {"east": "west", "west": "east", "north": "south", "south": "north"}
_CUTS = "chickenfarm_cuts"


# ----------------------------------------------------------------------------------------------------
# small helpers
# ----------------------------------------------------------------------------------------------------
def _dir_name(dx, dy):
    """World direction name of a horizontal unit step."""
    key = (int(round(dx)), int(round(dy)))
    for k, v in _HDIR.items():
        if v == key:
            return k
    raise ValueError("not a horizontal unit direction: %r" % (key,))


class _Frame:
    """The machine's local axes: u along `facing` (the egg's way), v toward the BACK (away from `front`), z up; the
    origin is the dispenser's cell, which spans u, v in [0, 1]."""

    def __init__(self, origin, facing, front):
        if facing not in _HDIR or front not in _HDIR:
            raise ValueError("facing / front must be north / east / south / west, not %r / %r" % (facing, front))
        eu, ef = _HDIR[facing], _HDIR[front]
        if eu[0] * ef[0] + eu[1] * ef[1] != 0:
            raise ValueError("front %r must be at right angles to facing %r" % (front, facing))
        self.o = tuple(int(math.floor(c + 1e-9)) for c in origin)
        self.eu, self.ev = eu, (-ef[0], -ef[1])
        self.facing, self.front, self.back = facing, front, _OPP[front]

    def cell(self, u, v, z):
        """World cell of local cell (u, v, z)."""
        return (self.o[0] + u * self.eu[0] + v * self.ev[0], self.o[1] + u * self.eu[1] + v * self.ev[1],
                self.o[2] + z)

    def point(self, u, v, z):
        """World point of local point (u, v, z)."""
        cx, cy = self.o[0] + 0.5, self.o[1] + 0.5
        return Vector((cx + (u - 0.5) * self.eu[0] + (v - 0.5) * self.ev[0],
                       cy + (u - 0.5) * self.eu[1] + (v - 0.5) * self.ev[1], self.o[2] + z))

    def local(self, p):
        """Local point of world point p."""
        dx, dy = p[0] - (self.o[0] + 0.5), p[1] - (self.o[1] + 0.5)
        return Vector((dx * self.eu[0] + dy * self.eu[1] + 0.5, dx * self.ev[0] + dy * self.ev[1] + 0.5,
                       p[2] - self.o[2]))

    def vec(self, du, dv, dz=0.0):
        """World vector of a local vector."""
        return Vector((du * self.eu[0] + dv * self.ev[0], du * self.eu[1] + dv * self.ev[1], dz))

    def name_of(self, du, dv):
        """World direction name of a local unit step."""
        d = self.vec(du, dv)
        return _dir_name(d.x, d.y)

    def yaw(self, du, dv):
        """Character yaw (radians, 0 = facing -Y) that faces the local direction (du, dv)."""
        d = self.vec(du, dv)
        return math.atan2(d.x, -d.y)


def _unique(name):
    base, n = name, 1
    while bpy.data.objects.get(name) is not None:
        n += 1
        name = "%s_%d" % (base, n)
    return name


def _rng(seed, *salt):
    return np.random.default_rng([int(seed) & 0x7FFFFFFF] + [int(s) & 0x7FFFFFFF for s in salt])


def _triangle(rng, spread):
    """RandomSource.triangle(0, spread): spread x (nextDouble - nextDouble)."""
    return float(spread) * (float(rng.random()) - float(rng.random()))


def _camera_object(camera):
    """The camera object of a Shot / a camera object; None otherwise."""
    if camera is None:
        return bpy.context.scene.camera
    if isinstance(camera, bpy.types.Object):
        return camera
    cam = getattr(camera, "camera", None)
    return cam if isinstance(cam, bpy.types.Object) else None


def _camera_pos(camera, frame):
    """World position of a camera at `frame` from its location keys (Shot cameras are keyed by shots._bake)."""
    cam = _camera_object(camera)
    if cam is None:
        return None
    return Vector([ch._val(cam, "location", i, frame) for i in range(3)])


def _cast(stage, shot, things):
    """Register items / fixtures with a films.lookdev.Stage and declare them in the shot (engine.animals' rule)."""
    if stage is None:
        if shot is not None:
            raise ValueError("shot= needs stage=: the Stage that owns the shot")
        return
    for it in things:
        stage.cast[it.name] = it
    if shot is not None:
        stage.use(shot, *things)


def _shown_at(target, frame):
    """Is a Character / Animal / DroppedItem shown (per-shot switch) at `frame`?"""
    shown = getattr(target, "_shown", None)
    if shown is None:
        shown = getattr(target, "_vis", None)
    if not shown:
        return True
    return bool(mobs._state_at(shown, frame, True))


# ----------------------------------------------------------------------------------------------------
# THE MACHINE
# ----------------------------------------------------------------------------------------------------
def _cut_registry(v):
    """{cutaway name: {cell: state id}} of this module's cutaways that wait for finish()."""
    return v.sets.setdefault(_CUTS, {})


def cut(where, name, cells):
    """Register cells of the World as a camera cutaway: they leave the World now (so every face next to them is
    drawn, and they are not in the village mesh) and finish() meshes them as Village.cutaways[name]
    (Stage.see_through / remove). Returns the cells that held a block."""
    world, _coll, v, _b = fixtures._where(where)
    reg = _cut_registry(v)
    if name in reg or name in v.cutaways:
        raise KeyError("cutaway %r exists already" % (name,))
    got = {}
    for c in cells:
        c = tuple(int(math.floor(x + 1e-9)) for x in c)
        sid = world.blocks.pop(c, None)
        if sid is not None:
            got[c] = sid
    reg[name] = got
    return sorted(got)


def _culled(mat):
    """A copy of a block material whose BACK faces are fully transparent (cached as '<name> culled'): the game draws
    block faces with back-face culling, Cycles draws both sides. Seen through a glass block the far face's border and
    streaks would otherwise frame a second, perspective-shifted box inside the first."""
    name = mat.name + " culled"
    got = bpy.data.materials.get(name)
    if got is not None:
        return got
    c = mat.copy()
    c.name = name
    nt = c.node_tree
    outs = [n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"]
    out = next((n for n in outs if n.is_active_output), outs[0])
    src = out.inputs["Surface"].links[0].from_socket
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    clear = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(geo.outputs["Backfacing"], mix.inputs[0])
    nt.links.new(src, mix.inputs[1])
    nt.links.new(clear.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    c["mc_backface_culled"] = True
    return c


def _glass_objects(world, coll, cells, name):
    """The machine's glass blocks as objects (fixtures' connected-glass faces), every face that lies on a partial
    neighbour's boundary (slab side, hopper rim, sign post) moved GLASS_NUDGE into the glass block: coplanar with
    that neighbour's face it renders black (bug 1); their material culls back faces as the game does (_culled), and
    they are invisible to shadow and diffuse rays (no contact shadow of the texels on the slab fronts behind them).
    Returns {cell: Object}."""
    own = set(cells)
    base_for = fixtures._material_for("glass")

    def mat_for(q):
        """fixtures' glass material for this quad, as its back-face-culled copy."""
        return _culled(base_for(q))

    out = {}
    for c in cells:
        quads = []
        for q in fixtures._glass_quads(world, c, "glass", own):
            if q.cull is not None:
                o = mc.DIR_BLENDER[q.cull]
                n = (c[0] + o[0], c[1] + o[1], c[2] + o[2])
                nid = world.block_id(*n)
                if nid is not None and nid != "glass" and not world.is_full_cube(*n):
                    d = mc.DIR_VEC[q.cull]
                    s = GLASS_NUDGE * 16.0
                    pts = [(p[0] - d[0] * s, p[1] - d[1] * s, p[2] - d[2] * s) for p in q.pts]
                    q = mc.Quad(pts, q.uvs, q.texture, q.tintindex, q.overlay, q.cull, q.facing, q.thin, q.shade)
                    q.mask = 0
            quads.append(q)
        if not quads:
            continue
        ob = mc.quads_object("%s_glass_%d_%d_%d" % ((name,) + c), quads, mat_for, coll, origin=(0.0, 0.0, 16.0))
        ob.location = (float(c[0]), float(c[1]), float(c[2]))
        ob["mc_block"] = "glass"
        ob.visible_shadow = False                    # block light casts no shadows; the slot-side face, 0.002 off
        ob.visible_diffuse = False                   # the slab's front, shadowed it and darkened its occlusion into
        out[c] = ob                                  # a black mirror of the glass texture (seen from the room)
    return out


def _area_light(coll, name, centre, normal, along, size_along, size_across, watts, color, shadow=True,
                smooth=fixtures.LAVA_SMOOTH):
    """An AREA light (rectangle size_along x size_across, its first side along `along`) at `centre` shining along
    `normal`, invisible to camera and glossy rays, smoothed falloff as fixtures' lava light (smooth=0: the plain
    physical falloff, for a panel that lights the faces right in front of it: the smoothed falloff scales the
    light by d^2 / (d^2 + smooth), nothing at 0.05). shadow=False: it casts no shadow (the game's block light casts
    none from entities; a light that stands in for a cell's light level)."""
    data = bpy.data.lights.new(name, "AREA")
    data.shape = "RECTANGLE"
    data.size, data.size_y = float(size_along), float(size_across)
    data.color = color
    data.energy = float(watts)
    data.use_shadow = bool(shadow)
    try:
        data.spread = math.pi
    except (AttributeError, TypeError):
        pass
    if smooth > 0:
        fixtures._smooth_falloff(data, smooth)
    ob = bpy.data.objects.new(_unique(name), data)
    z = -Vector(normal).normalized()                     # an area light shines along its local -Z
    x = Vector(along).normalized()
    y = z.cross(x)
    ob.rotation_euler = Matrix((x, y, z)).transposed().to_euler()
    ob.location = centre
    ob.visible_camera = False
    ob.visible_glossy = False
    ob["mc_light"] = "lava"
    ob["base_energy"] = float(watts)
    coll.objects.link(ob)
    return ob


def cooker(where, dispenser, facing="east", front="south", length=4, tube=3, coop=1, name="cooker", signs=True,
           sign_lines=("", "Lava", "Chicken", ""), sign_at=None, chest=True, wall="stone", back="stone_bricks",
           ceiling_watts=CEILING_WATTS, front_watts=FRONT_WATTS, board_watts=BOARD_WATTS, glass_watts=GLASS_WATTS,
           back_watts=BACK_WATTS, color=None, bounce=False):
    """Build the slab-over-hopper chicken cooker into the World of `where` (the village builder inside the edit
    hook, or a fixtures.site): see the module docstring. Call it LAST in the hook. Returns its dict (v.sets[name])."""
    world, coll, v, b = fixtures._where(where)
    L, tube, coop = int(length), int(tube), int(coop)
    if L < 1 or tube < 1 or coop < 0:
        raise ValueError("length and tube must be at least 1, coop at least 0")
    if name in v.sets:
        raise KeyError("a set %r exists already" % (name,))
    F = _Frame(dispenser, facing, front)
    cells = {}
    hop = {}

    def put(role, u, vv, z, block_id, props=None):
        c = F.cell(u, vv, z)
        world.set(c[0], c[1], c[2], block_id, props)
        cells.setdefault(role, []).append(c)
        return c

    def hopper(key, role, u, vv, z, facing_name):
        c = put(role, u, vv, z, "hopper", {"facing": facing_name, "enabled": "true"})
        hop[key] = fixtures.Hopper(c, facing_name, None)

    put("dispenser", 0, 0, 0, "dispenser", {"facing": facing, "triggered": "false"})
    for k in range(1, tube + 1):
        hopper("tube_%d" % k, "tube", 0, 0, k, "down")
    for j in range(1, coop + 1):                       # the coop's bowls on both sides, each pointing to the middle
        hopper("coop_back_%d" % j, "coop", 0, j, tube, F.front)
        hopper("coop_front_%d" % j, "coop", 0, -j, tube, F.back)
    for u in range(1, L + 1):
        hopper("collect_%d" % u, "collect", u, 0, -1, facing if u < L else F.front)
        put("slab", u, 0, 0, "smooth_stone_slab", {"type": "bottom", "waterlogged": "false"})
        put("cap", u, 0, 2, wall)
        put("cap", u, -1, 2, wall)
        put("floor", u, 0, -2, wall)
        if signs:
            put("sign", u, -1, 1, "oak_sign", {"rotation": str(SIGN_ROTATION[F.front]), "waterlogged": "false"})
        if u < L or not chest:
            put("floor", u, -1, -1, wall)
    if chest:
        hopper("feed", "feed", L, -1, -1, F.front)
        put("floor", L, -1, -2, wall)
        put("floor", L, -2, -2, wall)
    put("floor", 0, 0, -1, wall)
    put("floor", 0, 0, -2, wall)
    for z in (0, 1, 2):
        put("frame", 0, -1, z, wall)
    for z in (-1, 0, 1, 2):
        put("end", L + 1, 0, z, wall)
        put("frame", L + 1, -1, z, wall)
    coop_cells = set(cells.get("coop", ()))
    for u in range(0, L + 2):
        for z in (-1, 0, 1, 2):
            if F.cell(u, 1, z) not in coop_cells:
                put("back", u, 1, z, back)
    # the shell west of the tube: CUT only beside the hoppers above the dispenser (local z 1 .. tube - 1), so a tilt
    # down the tube sees them; the two cells behind and under the dispenser stay SOLID (its back is never bared: a
    # dispenser with nothing behind it reads broken to players). Until Dec 3 (the Lava Chicken lead's final pass)
    # z -1 .. tube - 1 were cut and fa05 covered the two lower cells with blocks of its own
    for z in (-1, 0):
        put("shell", -1, 0, z, wall)
    for z in range(1, tube):
        put("west", -1, 0, z, wall)
    chest_ob = None
    if chest:
        chest_ob = fixtures.chest(where, F.cell(L, -2, -1), F.front, name=name + "_chest")
        cells["chest"] = [F.cell(L, -2, -1)]
    if b is not None and hasattr(b, "show_undersides"):
        xs = [c[0] for cl in cells.values() for c in cl]
        ys = [c[1] for cl in cells.values() for c in cl]
        b.show_undersides(min(xs) - 1, min(ys) - 1, max(xs) + 1, max(ys) + 1)
    # the cutaways leave the World BEFORE the glass and the lava are drawn: their faces toward them must exist
    cut_names = []
    for role in ("back", "end", "west"):
        cut(where, "%s_%s" % (name, role), cells[role])
        cut_names.append("%s_%s" % (name, role))
    # the front glass: module-drawn (bug 1), the cells stay in the World as glass (solid, claimed)
    glass_cells = [F.cell(u, -1, 0) for u in range(1, L + 1)]
    for c in glass_cells:
        world.set(c[0], c[1], c[2], "glass")
    fixtures.claim(world, glass_cells)
    cells["glass"] = glass_cells
    glass = _glass_objects(world, coll, glass_cells, name)
    v.cutaways[name + "_glass"] = list(glass.values())
    cut_names.append(name + "_glass")
    # the lava, last (FluidRenderer reads its neighbours); its lights are the module's own two
    lava_cells = [F.cell(u, 0, 1) for u in range(1, L + 1)]
    cells["lava"] = lava_cells
    lava = fixtures.lava(where, lava_cells, light=False, name=name + "_lava")
    if not bounce:                                    # the lava texture's glow lights nothing diffusely: only the
        for ob in lava.objects:                       # game-coloured lights below do (set before any Fluid.show())
            ob.visible_diffuse = False
    tones = {k: (block_light_color(lv) if color is None else color) for k, lv in LIGHT_LEVELS.items()}
    down = _area_light(coll, name + "_lava_down", F.point(1.0 + L / 2.0, 0.5, 1.0 - 0.004), (0.0, 0.0, -1.0),
                       F.vec(1, 0), L, 1.0, ceiling_watts * L, tones["down"], shadow=False)   # no entity shadows
    out = _area_light(coll, name + "_lava_front", F.point(1.0 + L / 2.0, -0.004, 1.5), F.vec(0, -1), F.vec(1, 0),
                      L, 1.0, front_watts * L, tones["front"])
    lava.lights.extend([down, out])
    if signs and board_watts > 0:                     # the boards' fronts, from 0.35 in front of the sign row
        board = _area_light(coll, name + "_lava_boards", F.point(1.0 + L / 2.0, -1.35, 1.75), F.vec(0, 1),
                            F.vec(1, 0), L, 0.6, board_watts * L, tones["boards"])
        lava.lights.append(board)
    if glass_watts > 0:                               # the glass row's room faces, from just in front of them (a
        glass_light = _area_light(coll, name + "_lava_glass", F.point(1.0 + L / 2.0, -1.05, 0.5), F.vec(0, 1),
                                  F.vec(1, 0), L, 1.0, glass_watts * L, tones["glass"], shadow=False, smooth=0.0)
        lava.lights.append(glass_light)               # player at a window, 0.4 off the glass, is behind it: unlit)
    back_fill = None
    if back_watts > 0:                                # the back cutaway's faces (Cooker.from_behind keys it on)
        back_fill = _area_light(coll, name + "_back_fill", F.point(0.5 + (L + 2) / 2.0, 1.98, 1.0), F.vec(0, -1),
                                F.vec(1, 0), L + 2.0, 4.0, back_watts * (L + 2), tones["back"], shadow=False)
        back_fill["mc_light"] = "lava_back_fill"
        back_fill.hide_render = back_fill.hide_viewport = True   # off until a from_behind() shot
    sign_ob = None
    if signs and sign_lines and any(sign_lines):
        su = L if sign_at is None else int(sign_at)
        sign_ob = sign_text(where, F.cell(su, -1, 1), F.front, sign_lines, name=name + "_sign_text")
    # anchors
    anchors, yaws = {}, {}
    to_front, to_back, to_disp = F.yaw(0, -1), F.yaw(0, 1), F.yaw(-1, 0)
    for u in range(1, L + 1):
        for tag, vv in (("", 0.5), ("_front", 0.22), ("_back", 0.78)):
            k = "%s_chick_%d%s" % (name, u, tag)
            anchors[k], yaws[k] = F.point(u + 0.5, vv, SLAB_TOP), to_front
        if u < L:                                    # between the posts of signs u and u + 1, 0.4 off the glass
            k = "%s_window_%d" % (name, u)
            anchors[k], yaws[k] = F.point(u + 1.0, -1.4, 0.0), to_back
    if chest:
        k = name + "_chest_stand"
        anchors[k], yaws[k] = F.point(L + 0.5, -2.8, 0.0), to_back
    anchors[name + "_hen_center"] = F.point(0.5, 0.5, tube + HOPPER_BOWL)
    for j in range(1, coop + 1):
        anchors["%s_hen_back_%d_center" % (name, j)] = F.point(0.5, 0.5 + j, tube + HOPPER_BOWL)
        anchors["%s_hen_front_%d_center" % (name, j)] = F.point(0.5, 0.5 - j, tube + HOPPER_BOWL)
    anchors[name + "_dispenser_target"] = F.point(1.0, 0.5, 0.5)
    anchors[name + "_wall_target"] = F.point(L + 1.0, 0.5, 0.56)
    anchors[name + "_ceiling_target"] = F.point(1.0 + L / 2.0, 0.5, 1.0)
    if sign_ob is not None:
        su = L if sign_at is None else int(sign_at)
        anchors[name + "_sign_target"] = F.point(su + 0.5, -0.5, 1.83)
    unregistered = []
    v_anchors = getattr(v, "anchors", None)
    v_yaws = getattr(v, "yaws", None)
    if v_anchors is not None:
        for k, p in anchors.items():
            standing = not k.endswith(("_center", "_target"))
            cz = (int(math.floor(p[0])), int(math.floor(p[1])))
            if standing and (world.is_solid(cz[0], cz[1], int(math.floor(p[2] + 0.2)))
                             and not (world.block_id(cz[0], cz[1], int(math.floor(p[2] + 0.2))) or "").endswith("_slab")
                             or world.is_solid(cz[0], cz[1], int(math.floor(p[2] + 1.2)))):
                unregistered.append(k)               # the set has not dug the room there: kept here only
                continue
            v_anchors[k] = tuple(p)
            if v_yaws is not None and k in yaws:
                v_yaws[k] = yaws[k]
    res = dict(name=name, frame=F, length=L, tube=tube, coop=coop, cells=cells, hoppers=hop, chest=chest_ob,
               lava=lava, lights=list(lava.lights), back_fill=back_fill, glass=glass, sign=sign_ob, anchors=anchors,
               yaws=yaws,
               cutaways=cut_names, unregistered=unregistered, floor_z=F.o[2] + SLAB_TOP, ceiling_z=F.o[2] + 1.0,
               hen_z=F.o[2] + tube + HOPPER_BOWL, egg_start=F.point(0.5 + DISPENSE_OFFSET, 0.5, 0.5 + DISPENSE_LIFT))
    v.sets[name] = res
    return res


def _submesh(v, got, oname):
    """Mesh a set of cut cells (state ids) as their own objects, culled against the full cubes around them."""
    w = v.world
    sub = _blocks.World()
    sub._states, sub._state_ids, sub._baked, sub._variants = w._states, w._state_ids, w._baked, w._variants
    sub.blocks = dict(got)
    hidden = set()
    for c in got:
        for d in mc.DIRS:
            o = mc.DIR_BLENDER[d]
            n = (c[0] + o[0], c[1] + o[1], c[2] + o[2])
            if n not in got and n in w.blocks and w.is_full_cube(*n):
                hidden.add((c, d))
    sub.hidden_sides = hidden
    objs = sub.build(v.collection, oname)
    if hasattr(v, "face_count"):
        v.face_count += sub.last_face_count
    return objs


def finish(v, name="cooker"):
    """AFTER build_village (or the site's own World.build): mesh every cutaway registered with cut() and by
    cooker() into Village.cutaways, and return the Cooker."""
    for cname, got in _cut_registry(v).items():
        if cname not in v.cutaways:
            v.cutaways[cname] = _submesh(v, got, cname) if got else []
    res = v.sets.get(name)
    if res is None:
        raise KeyError("no cooker %r in this village: call chickenfarm.cooker(b, ...) in the build_village hook" % name)
    ck = res.get("cooker")
    if ck is None:
        ck = res["cooker"] = Cooker(v, res)
    return ck


class Cooker:
    """The built machine: see the module docstring (PUBLIC API, Cooker)."""

    def __init__(self, v, res):
        self.v, self.res, self.name = v, res, res["name"]
        self.frame = res["frame"]
        self.length, self.tube, self.coop = res["length"], res["tube"], res["coop"]
        self.cells, self.hoppers, self.chest, self.lava = res["cells"], res["hoppers"], res["chest"], res["lava"]
        self.lights, self.glass, self.sign = res["lights"], res["glass"], res["sign"]
        self.back_fill = res.get("back_fill")
        self._behind = []                    # [(first, last)] frames of the from_behind() shots
        self.cooked = []                     # cook() records: dict(name, frame, gone, tip, head)
        self.anchors, self.yaws, self.cutaways = res["anchors"], res["yaws"], res["cutaways"]
        self.floor_z, self.ceiling_z, self.hen_z = res["floor_z"], res["ceiling_z"], res["hen_z"]
        self.egg_start = res["egg_start"]
        self.wall_u = self.length + 1.0
        self.fired = []

    def __repr__(self):
        return "<Cooker %s: %d slabs, dispenser at %s facing %s>" % (self.name, self.length, self.frame.o,
                                                                     self.frame.facing)

    def register(self, st):
        """Put the chest and the lava in st.cast (st.use(shot, ck.chest, ck.lava) in every shot that sees them)."""
        for thing in (self.chest, self.lava):
            if thing is not None:
                st.cast[thing.name] = thing

    def chick_spot(self, u, side="front"):
        """World point on slab u (1 = the dispenser end): side 'front' / 'back' (0.22 from the wall) or 'middle'."""
        return self.frame.point(int(u) + 0.5, {"front": 0.22, "back": 0.78, "middle": 0.5}[side], SLAB_TOP)

    # ------------------------------------------------------------------ eggs upstairs and down the tube
    def lay(self, hen, frame, hopper=None, busy_since=None, item="egg", seed=0, stage=None, shot=None):
        """A hen in a coop bowl lays (Chicken.aiStep): see the module docstring. Returns the DroppedItem, or None
        when the hopper is idle and takes the egg on its spawn tick."""
        f = int(round(frame))
        hp = hopper if hopper is not None else self.hoppers["tube_%d" % self.tube]
        if isinstance(hp, str):
            hp = self.hoppers[hp]
        if busy_since is False:
            hp.takes.append((f, item))
            hp._free_at = max(hp._free_at, f + HOPPER_TICKS * TICK)
            return None
        hp.busy(f - TICK if busy_since is None else float(busy_since))
        free = hp._free_at
        if free <= f + 1e-6:
            hp.takes.append((f, item))
            hp._free_at = f + HOPPER_TICKS * TICK
            return None
        feet = hen.pos_at(f)
        cx, cy = hp.cell[0] + 0.5, hp.cell[1] + 0.5
        reach = fixtures.HOPPER_BOWL_HALF - ITEM_BOX / 2.0
        r = _rng(seed, f, 4411)
        vel = [(r.random() * 2.0 - 1.0) * ITEM_TOSS[0], (r.random() * 2.0 - 1.0) * ITEM_TOSS[0], ITEM_TOSS[1]]
        p = [min(max(feet.x, cx - reach), cx + reach), min(max(feet.y, cy - reach), cy + reach), hp.bowl]
        track = [(float(f), tuple(p))]
        tick = 0
        while True:
            tick += 1
            t = f + tick * TICK
            vel[2] -= ITEM_GRAVITY
            for i, c in ((0, cx), (1, cy)):                 # the bowl's inner walls stop it sideways
                q = p[i] + vel[i]
                if abs(q - c) > reach:
                    q = c + math.copysign(reach, q - c)
                    vel[i] = 0.0
                p[i] = q
            p[2] += vel[2]
            landed = p[2] <= hp.bowl
            if landed:
                p[2], vel[2] = hp.bowl, 0.0
            k = ITEM_DRAG * (0.6 if landed else 1.0)
            vel = [vel[0] * k, vel[1] * k, vel[2] * ITEM_DRAG]
            track.append((t, tuple(p)))
            if t >= free - 1e-6 or tick > 200:
                break
        gone = int(math.ceil(track[-1][0] - 1e-6))
        egg = mobs.make_dropped_item(item, seed=seed, name="%s_%s_%d" % (hen.name, item, f))
        egg.drop(f, track[0][1], velocity=(0.0, 0.0, 0.0))
        for i in range(3):
            ch._segment(egg.root, "location", i, [(tt, pp[i], "LINEAR") for tt, pp in track], "LINEAR")
        egg.rest_pos = None
        egg.animate(f, gone)
        egg.pick_up(gone)
        hp.takes.append((gone, egg.name))
        hp._free_at = track[-1][0] + HOPPER_TICKS * TICK
        egg.track = track
        egg.gone = gone
        _cast(stage, shot, [egg])
        return egg

    def route(self, frame_in, hops=None):
        """The frame an egg taken by Mom's hopper on frame_in is in the dispenser: hops (default: the tube's
        hoppers) x 8 ticks (HopperBlockEntity.MOVE_ITEM_SPEED). Nothing of it is drawn on the way."""
        hops = self.tube if hops is None else int(hops)
        return int(math.ceil(frame_in + hops * HOPPER_TICKS * TICK - 1e-6))

    # ------------------------------------------------------------------ the dispenser fires
    def _spread(self, spread, seed):
        if spread is None:
            return (0.0, 0.0, 0.0)
        if isinstance(spread, str):
            if spread == "hero":
                return self.hero_spread()
            if spread == "game":
                r = _rng(seed, 5507)
                return tuple(_triangle(r, EGG_SPREAD) for _k in range(3))
            raise ValueError("spread must be None, 'hero', 'game' or (su, sv, sz), not %r" % (spread,))
        sp = tuple(float(c) for c in spread)
        if len(sp) != 3 or any(abs(c) > EGG_SPREAD + 1e-12 for c in sp):
            raise ValueError("a spread is (su, sv, sz), each within +-%.4f (the game's triangle), not %r"
                             % (EGG_SPREAD, spread))
        return sp

    def flight(self, spread=(0.0, 0.0, 0.0), others=(), frame=None, max_ticks=80):
        """The thrown egg's path in local axes (see the module docstring): dict(ticks [local points p0..p_{k-1}],
        k (the hit tick), t (fraction of tick k), hit, point_local, point (world), velocity (local, at the hit),
        world [world points p0..p_{k-1}], chick (the Animal hit or None))."""
        su, sv, sz = spread
        L = self.length
        p = Vector((0.5 + DISPENSE_OFFSET, 0.5, 0.5 + DISPENSE_LIFT))
        v = Vector(((1.0 + su) * EGG_POWER, sv * EGG_POWER, sz * EGG_POWER))
        pts = [p.copy()]
        for k in range(1, max_ticks + 1):
            v.z -= EGG_GRAVITY
            v *= EGG_DRAG
            q = p + v
            hits = []
            if v.x > 0 and q.x >= self.wall_u:
                hits.append(((self.wall_u - p.x) / v.x, "wall"))
            if v.z < 0 and q.z <= SLAB_TOP:
                t = (SLAB_TOP - p.z) / v.z
                if 1.0 <= p.x + t * v.x <= self.wall_u:
                    hits.append((t, "floor"))
            if v.y < 0 and q.y <= 0.0:
                hits.append(((0.0 - p.y) / v.y, "front"))
            if v.y > 0 and q.y >= 1.0:
                hits.append(((1.0 - p.y) / v.y, "back"))
            if v.z > 0 and q.z >= 2.0:
                hits.append(((2.0 - p.z) / v.z, "cap"))
            if frame is not None and others:
                margin = max(0.0, min(MARGIN[2], (k - MARGIN[0]) / MARGIN[1]))      # tickCount = k (MARGIN)
                for c in others:
                    t = self._ray_box(p, v, c, frame + k * TICK, margin)
                    if t is not None:
                        hits.append((t, "chick:" + c.name))
            hits = [h for h in hits if 0.0 <= h[0] <= 1.0]
            if hits:
                t, what = min(hits, key=lambda h: h[0])
                hp = p + v * t
                chick = None
                if what.startswith("chick:"):
                    chick = next(c for c in others if c.name == what[6:])
                return dict(ticks=pts, k=k, t=t, hit=what, point_local=hp, point=self.frame.point(*hp),
                            velocity=v.copy(), world=[self.frame.point(*q_) for q_ in pts], chick=chick)
            p = q
            pts.append(p.copy())
        raise RuntimeError("an egg that never lands: %r" % (spread,))

    def _ray_box(self, p, v, chick, frame, margin):
        """Fraction along p -> p + v (local) where the ray enters the chick's box (inflated by margin), or None."""
        c = self.frame.local(chick.pos_at(frame))
        w, h = getattr(chick, "size", CHICK_BOX)
        lo = (c.x - w / 2.0 - margin, c.y - w / 2.0 - margin, c.z - margin)
        hi = (c.x + w / 2.0 + margin, c.y + w / 2.0 + margin, c.z + h + margin)
        t0, t1 = 0.0, 1.0
        for i in range(3):
            if abs(v[i]) < 1e-12:
                if not lo[i] <= p[i] <= hi[i]:
                    return None
                continue
            a, b = (lo[i] - p[i]) / v[i], (hi[i] - p[i]) / v[i]
            if a > b:
                a, b = b, a
            t0, t1 = max(t0, a), min(t1, b)
            if t0 > t1:
                return None
        return t0

    def hero_spread(self, z=0.56):
        """The vertical spread (0, 0, sz) within the game's range whose egg reaches the end wall at local height z
        (bisection; the wall-hit height rises with sz). Raises if no egg of the game reaches the wall there."""
        def height(sz):
            f = self.flight((0.0, 0.0, sz))
            return f["point_local"].z if f["hit"] == "wall" else None

        lo, hi = -EGG_SPREAD, EGG_SPREAD
        if height(hi) is None or height(hi) < z:
            raise ValueError("no egg of the game reaches this end wall at z %.2f (length %d)" % (z, self.length))
        for _i in range(60):                               # the lowest sz that reaches the wall, then up to z
            mid = (lo + hi) / 2.0
            hgt = height(mid)
            if hgt is None or hgt < z:
                lo = mid
            else:
                hi = mid
        return (0.0, 0.0, hi)

    def wall_chance(self, n=20000, seed=1):
        """The share of the game's eggs (triangle spread on every axis) that reach this end wall."""
        r = _rng(seed, 77)
        hit = 0
        for _i in range(int(n)):
            sp = tuple(_triangle(r, EGG_SPREAD) for _k in range(3))
            if self.flight(sp)["hit"] == "wall":
                hit += 1
        return hit / float(n)

    def hatch_spot(self, p, size=CHICK_BOX):
        """Where a newborn hatched at the local egg point p stands (its FEET, local), or None when the game finds no
        free place and spawns no chick. ThrownEgg.onHit snapTo()s the chick to the egg's position, then
        Entity.fudgePositionAfterSizeChange(ZERO_SIZED_DIMENSIONS) looks for its CENTRE (CollisionGetter
        .findFreePosition) inside a box of the chick's size (+1e-6) around the egg point, outside every block
        collision box inflated by half the chick, closest to the egg point; feet = centre - height / 2. In this slot
        the boxes are the end wall and the dispenser (u), the glass and the back wall (v), the slab and the stone cap
        (z); lava, signs and the slot's air have none. So: feet z = max(0.5, egg z - 0.2), 0.15 off the wall."""
        w, h = size
        half = (w / 2.0 + 5e-7, w / 2.0 + 5e-7, h / 2.0 + 5e-7)
        lo = (1.0 + w / 2.0, w / 2.0, SLAB_TOP + h / 2.0)
        hi = (self.wall_u - w / 2.0, 1.0 - w / 2.0, 2.0 - h / 2.0)
        c = []
        for i in range(3):
            x = min(max(float(p[i]), lo[i]), hi[i])
            if abs(x - float(p[i])) > half[i] + 1e-9:
                return None
            c.append(x)
        return Vector((c[0], c[1], c[2] - h / 2.0))

    def fire(self, frame, item="egg", spread="hero", hatch=1, chick=None, others=(), camera=None, seed=0, smoke=True,
             near=None, strict=True, stage=None, shot=None, glow=0.3, since=None, streak=False):
        """The dispenser throws an egg ON `frame`: see the module docstring. Returns the dict described there."""
        f0 = int(round(frame))
        F = self.frame
        sp = self._spread(spread, seed)
        fl = self.flight(sp, others=others, frame=f0)
        k, t = fl["k"], fl["t"]
        time_hit = f0 + k * TICK                           # the server tick of the hit: egg gone, burst, chick
        frame_hit = int(math.ceil(time_hit - 1e-6))
        if fl["chick"] is not None and strict:
            raise ValueError("the egg hits %s on its way (ThrownEgg.onHitEntity): park the chicks off its line "
                             "(anchors <name>_chick_<u>_front / _back) or pass strict=False" % fl["chick"].name)
        coll = fx._collection()
        cams = fx._camera_arg(camera)
        # the egg (ThrownItemRenderer: the item, GROUND transform, facing the camera on every axis)
        holder = bpy.data.objects.new(_unique("%s_egg_%d" % (self.name, f0)), None)
        holder.empty_display_size = 0.1
        coll.objects.link(holder)
        sprite = mc.item_object(item, coll)
        sprite.name = holder.name + "_sprite"
        sprite.parent = holder
        sprite.matrix_parent_inverse = Matrix.Identity(4)
        disp = mobs._display_matrix(mobs._ground_display(mobs._model_chain("item/" + item)))
        sprite.matrix_basis = Matrix.Rotation(-math.pi / 2.0, 4, "X") @ disp
        world_pts = fl["world"]
        times = [float(f0)] + [f0 + (j + 1) * TICK for j in range(len(world_pts))]
        pts = [world_pts[0]] + list(world_pts)
        for i in range(3):
            fx._write(holder, "location", i, times, [q[i] for q in pts], "LINEAR")
        holder.location = world_pts[0]
        fx._face_camera(holder, cams)
        if near is None:
            cp = _camera_pos(camera, f0)
            near = cp is not None and (cp - world_pts[0]).length < NEAR_HIDE[1]
        first = int(math.ceil(f0 + NEAR_HIDE[0] * TICK - 1e-6)) if near else f0
        mobs._visibility_curve(sprite, [(first, first < frame_hit), (frame_hit, False)], before=False)
        if not streak:                                       # the game draws it crisp, one image a frame
            sprite.cycles.use_motion_blur = False
            holder.cycles.use_motion_blur = False
        # the break: 8 ITEM particles of the egg at the hit point (entity event 3)
        r = _rng(seed, f0, 3)
        hp = fl["point"]
        vels = [Vector(tuple((float(r.random()) - 0.5) * EGG_BURST[1] for _k in range(3)))
                for _i in range(EGG_BURST[0])]
        burst = item_burst(item, time_hit, [hp] * EGG_BURST[0], vels, camera=camera, village=self.v, glow=glow,
                           seed=seed * 31 + f0)
        puff = None
        if smoke:
            puff = smoke_puff(F.point(1.0, 0.5, 0.5), F.vec(1, 0), f0, camera=camera, seed=seed, village=self.v)
        # hatching (ThrownEgg.onHit)
        if hatch == "game":
            rr = _rng(seed, f0, 8)
            hatch = (4 if rr.random() < QUAD_CHANCE else 1) if rr.random() < HATCH_CHANCE else 0
        hatch = int(hatch)
        babies = [] if chick is None else (list(chick) if isinstance(chick, (list, tuple)) else [chick])
        if hatch and len(babies) < hatch:
            raise ValueError("hatch=%d needs that many chicks (chick=...): built with make_chicken(baby=True)" % hatch)
        hl = fl["point_local"]
        vel = fl["velocity"]
        spot = self.hatch_spot(hl)                           # the newborn's FEET (local), or None: no free place
        burns = False
        if spot is None:                                     # ThrownEgg.onHit: the loop stops, no chick
            hatch = 0
        else:
            top = spot.z + CHICK_BOX[1]
            burns = top > 1.0 + 1e-9
            if hatch and burns and strict:
                raise ValueError("this egg hatches its chick %.3f into the lava (box top %.3f > 1.0): it would burn "
                                 "at once (no egg of the game does that in a slot with its lava 0.5 above the slab); "
                                 "use strict=False to show it anyway" % (top - 1.0, top))
        fwd = F.vec(vel.x, vel.y)
        yaw = math.atan2(-fwd.x, fwd.y) if fwd.length > 1e-9 else F.yaw(-1, 0)   # yRot of the egg: facing back
        placed = []
        for i, c in enumerate(babies[:hatch]):
            pos = F.point(spot.x, spot.y, spot.z)
            if i:                                            # four: the same spot (the game stacks them; they push apart)
                pos = pos + F.vec(-0.05 * i, (-1) ** i * 0.06)
            hide = since if since is not None else (shot.frame_start if shot is not None else -10 ** 6)
            c._gone.append((int(hide), True))                # not there before it hatches
            c._sync()
            c.place(frame_hit, pos, yaw)
            if spot.z > SLAB_TOP + 1e-6:                     # an egg that hit the wall above 0.7: a short fall
                c.fall(frame_hit, (pos.x, pos.y, self.floor_z))
            placed.append(c)
        out = dict(frame_launch=f0, frame_hit=frame_hit, time_hit=time_hit, hit=fl["hit"], point=hp, spread=sp,
                   egg=holder, sprite=sprite, burst=burst, smoke=puff, chicks=placed, hatched=hatch, track=world_pts,
                   burns=burns and bool(hatch), first_visible=first, item=item,
                   feet=None if spot is None else F.point(spot.x, spot.y, spot.z))
        self.fired.append(out)
        return out

    # ------------------------------------------------------------------ the lava tick
    def cook(self, adult, frame, camera=None, feathers=0, seed=0, stage=None, shot=None, village=None, strict=True):
        """cook() with this machine's collection hopper under the chicken and the lava's underside as ceiling.
        The dying body tips over to its LEFT (engine.animals die(): Cooker.tip_side); strict raises when it would
        tip into a cutaway that a camera sees through while it lies there (the game's wall would hide it: drawn
        there it is an unlit silhouette over the lava's revealed face). The result adds 'tip' (local (du, dv) and
        the side's name) and 'head' (where the top of the box lands, world)."""
        f = int(round(frame))
        u = int(math.floor(self.frame.local(adult.pos_at(f)).x))
        u = min(max(u, 1), self.length)
        tip, side, head, cells = self.tip_side(adult, f)
        res = cook(adult, frame, camera=camera, feathers=feathers, seed=seed, hopper=self.hoppers["collect_%d" % u],
                   ceiling=self.ceiling_z, village=self.v if village is None else village, stage=stage, shot=shot,
                   slot=self)
        rec = dict(name=adult.name, frame=f, gone=res["gone"], tip=tip, side=side, head=head, cells=cells)
        self.cooked.append(rec)
        res["tip"], res["head"] = (tip, side), head
        if strict:
            self._check_tip(rec)
        return res

    def tip_side(self, adult, frame):
        """Where a chicken dying on `frame` tips over (animals' die(): to its LEFT about its feet, 90 degrees):
        (local (du, dv), side name 'end' | 'dispenser' | 'front' | 'back', head (world point where the top of its
        0.7 box lands), [world cells the lying body reaches into])."""
        F = self.frame
        yaw = adult.yaw_at(int(round(frame)))
        left = Vector((math.cos(yaw), math.sin(yaw), 0.0))
        du = left.x * F.eu[0] + left.y * F.eu[1]
        dv = left.x * F.ev[0] + left.y * F.ev[1]
        if abs(du) >= abs(dv):
            side = "end" if du > 0 else "dispenser"
        else:
            side = "back" if dv > 0 else "front"
        feet = adult.pos_at(int(round(frame)))
        h = getattr(adult, "size", HEN_BOX)[1]
        cells = []
        for k in (0.35, 0.55, h + 0.05):                    # the lying body, 0.2 over the slab
            p = F.local(feet + left * k)
            c = F.cell(int(math.floor(p.x)), int(math.floor(p.y)), int(math.floor(p.z + 0.2)))
            if c not in cells:
                cells.append(c)
        return (du, dv), side, feet + left * h, cells

    def tip_yaw(self, toward="end"):
        """The yaw at which a dying chicken tips toward `toward` ('end' | 'dispenser' | 'front' | 'back', or a local
        (du, dv)): it tips to its left, so it faces 90 degrees to the right of that side. 'end' / 'dispenser' keep
        the body in the slot; 'back' lays it in the back wall (hidden there in the game: never with a camera behind
        the slot); 'front' against the glass."""
        d = {"end": (1, 0), "dispenser": (-1, 0), "front": (0, -1), "back": (0, 1)}.get(toward, toward)
        w = self.frame.vec(float(d[0]), float(d[1]))
        return math.atan2(w.y, w.x)

    def _cut_seen(self, cutaway, frame):
        """Is the module's cutaway `cutaway` invisible to the camera (from_behind, Stage.see_through / remove) at
        `frame`?"""
        if cutaway == self.name + "_back" and any(a <= frame <= b for a, b in self._behind):
            return True
        for ob in (self.v.cutaways.get(cutaway) or [])[:1]:
            for fc in shots.fcurves_of(ob):
                if fc.data_path in ("visible_camera", "hide_render"):
                    v = fc.evaluate(frame)
                    if (fc.data_path == "visible_camera" and v < 0.5) or (fc.data_path == "hide_render" and v > 0.5):
                        return True
        return False

    def _check_tip(self, rec):
        """Raise when a cooked chicken's body lies in a cutaway seen through by a camera while it is drawn."""
        for role in ("back", "end", "west"):
            cut_cells = set(self.cells.get(role, ()))
            hit = [c for c in rec["cells"] if c in cut_cells]
            if not hit:
                continue
            name = "%s_%s" % (self.name, role)
            seen = [f for f in range(rec["frame"], rec["gone"] + 1) if self._cut_seen(name, f)]
            if seen:
                raise ValueError(
                    "%s dies on frame %d and tips to its left into the %s wall (cells %s), which a camera sees "
                    "through on frames %d-%d (%s): the game's wall would hide the body; drawn it is an unlit "
                    "silhouette. Turn it first (yaw=ck.tip_yaw('end') or 'dispenser': it tips along the slot), film it "
                    "from the room through the glass, or pass strict=False" % (
                        rec["name"], rec["frame"], role, hit, seen[0], seen[-1], name))

    def from_behind(self, st, shot):
        """A shot from behind the slot: st.see_through(shot, '<name>_back') and the back fill on for that shot (a
        shadowless area light in the back cutaway facing the slot, level-13 colour: the slab, hopper and floor backs
        the cutaway reveals are lit as the empty cells behind them would light them; without it they render black).
        A back camera sees the lava's BACK face (a wall of lava over the slot), not its underside. Raises if a chicken
        cooked in this shot tips into the back wall (see cook())."""
        st.see_through(shot, self.name + "_back")
        a, b = int(shot.frame_start), int(shot.frame_end)
        if (a, b) not in self._behind:
            self._behind.append((a, b))
        if self.back_fill is not None:
            events = []
            for f0, f1 in sorted(self._behind):
                events += [(f0, True), (f1 + 1, False)]
            mobs._visibility_curve(self.back_fill, events, before=False)
        for rec in self.cooked:
            self._check_tip(rec)
        return shot

    def inside_slot(self, p, half=ITEM_BOX / 2.0):
        """Clamp a world point into the slot's air (its sides), keeping a box of half-width `half` clear of them."""
        q = self.frame.local(p)
        q.y = min(max(q.y, half), 1.0 - half)
        q.x = min(max(q.x, 1.0 + half), self.wall_u - half)
        return self.frame.point(*q)

    # ------------------------------------------------------------------ the farmer
    def _outlines(self):
        """World-space outline boxes of the machine's blocks a pick ray can stop at."""
        F = self.frame
        boxes = []
        for role in ("glass", "cap", "end", "frame", "dispenser", "back", "floor", "west", "shell", "tube", "coop"):
            for c in self.cells.get(role, ()):
                boxes.append((c[0], c[1], c[2], c[0] + 1.0, c[1] + 1.0, c[2] + 1.0))
        for c in self.cells.get("slab", ()):
            boxes.append((c[0], c[1], c[2], c[0] + 1.0, c[1] + 1.0, c[2] + SLAB_TOP))
        for c in self.cells.get("sign", ()):
            boxes.append((c[0] + 0.25, c[1] + 0.25, c[2], c[0] + 0.75, c[1] + 0.75, c[2] + 1.0))
        del F
        return boxes

    def reach(self, player, chick, frame):
        """Can the player use an item on the chick at `frame`? The game: the chick's box within 3.0 of his eye
        (Player.isWithinEntityInteractionRange) and the pick ray to it not stopped by a block outline first
        (fluids do not count). Returns dict(ok, distance, blocked (the box that stops it, or None), eye, target)."""
        f = int(round(frame))
        eye = player.eye_point(f)
        c = chick.pos_at(f)
        w, h = getattr(chick, "size", CHICK_BOX)
        lo = Vector((c.x - w / 2.0, c.y - w / 2.0, c.z))
        hi = Vector((c.x + w / 2.0, c.y + w / 2.0, c.z + h))
        near = Vector(tuple(min(max(eye[i], lo[i]), hi[i]) for i in range(3)))
        dist = (near - eye).length
        mid = (lo + hi) / 2.0
        targets = [mid, Vector((mid.x, mid.y, hi.z - 0.02))] + [Vector((x, y, hi.z - 0.02)) for x in (lo.x + 0.02, hi.x - 0.02)
                                                             for y in (lo.y + 0.02, hi.y - 0.02)]
        boxes = self._outlines()
        blocked, target = None, None
        for tg in targets:                                   # the crosshair may rest on any part of the box
            hit = self._first_box(eye, tg, boxes)
            if hit is None:
                target, blocked = tg, None
                break
            if blocked is None:
                blocked = hit
        return dict(ok=dist < REACH and target is not None, distance=dist, blocked=None if target is not None
                    else blocked, eye=eye, target=target if target is not None else mid)

    @staticmethod
    def _first_box(eye, target, boxes):
        """The first box the segment eye -> target passes through (None: a clear view)."""
        d = target - eye
        for bx in boxes:
            t0, t1, ok = 0.0, 1.0, True
            for i in range(3):
                if abs(d[i]) < 1e-12:
                    if not bx[i] <= eye[i] <= bx[i + 3]:
                        ok = False
                        break
                    continue
                a, b = (bx[i] - eye[i]) / d[i], (bx[i + 3] - eye[i]) / d[i]
                if a > b:
                    a, b = b, a
                t0, t1 = max(t0, a), min(t1, b)
                if t0 > t1:
                    ok = False
                    break
            if ok and t0 < 1.0:
                return bx
        return None

    def feed(self, player, chick, frame, camera=None, seed=0, glow=None, reach_check=True):
        """feed() with this machine's reach() (ValueError when the game would not let him reach the chick)."""
        return feed(player, chick, frame, camera=camera, seed=seed, glow=glow,
                    reach=self.reach(player, chick, frame) if reach_check else None)

    def take(self, player, frame, item="cooked_chicken", hold_at=None, close_at=None):
        """The farmer opens the chest (use: arm swing ON frame, the lid rises over 12 frames), and the item is in his
        right hand from hold_at (default frame + 14); the lid shuts from close_at (default frame + 20). Opening the
        chest is the GUI in the game: nothing else shows. Returns dict(open, hold, close, shut, item)."""
        if self.chest is None:
            raise ValueError("this cooker has no chest (cooker(..., chest=True))")
        f = int(round(frame))
        fx.arm_swings(player, [f])
        opened = self.chest.open(f)
        hold = f + 14 if hold_at is None else int(hold_at)
        close = f + 20 if close_at is None else int(close_at)
        ob = player.hold(item, frame=hold)
        shut = self.chest.close(close)
        return dict(open=opened, hold=hold, close=close, shut=shut, item=ob)


# ----------------------------------------------------------------------------------------------------
# CHICKENS: variants, growing up, feeding
# ----------------------------------------------------------------------------------------------------
def make_chicken(name="chicken", baby=False, variant="temperate", collection=None):
    """engine.animals' chicken or chick with the variant's texture (temperate / warm; a cold CHICK): see the module
    docstring. The returned Animal has .variant."""
    if variant == "temperate":
        c = animals.make_chicken(name, baby=baby, collection=collection)
        c.variant = variant
        return c
    if variant not in ("warm", "cold"):
        raise ValueError("chicken variant must be temperate / warm / cold, not %r" % (variant,))
    if variant == "cold" and not baby:
        raise ValueError("a cold ADULT chicken has its own model (ColdChickenModel), not built: use temperate / warm")
    kind = "chick" if baby else "chicken"
    info = animals._KINDS[kind]
    spec = info["spec"]()
    key, sheet = animals.animal_sheet("entity/chicken/chicken_%s%s" % (variant, "_baby" if baby else ""))
    col = ch._collection(collection)
    parts = ch._build_rig(name, spec, sheet, ch._sheet_material(key, sheet), col)
    parts["hips"].location.z += animals.GROUND_EPS
    c = animals.Chicken(name, kind, parts, spec, key, sheet)
    c.variant = variant
    return c


def add_chicken(st, name="chicken", baby=False, variant="temperate"):
    """A chicken of a variant registered with a films.lookdev.Stage (built on first use)."""
    c = st.cast.get(name)
    if c is None:
        c = st.cast[name] = make_chicken(name, baby=baby, variant=variant)
    return c


def next_tick(frame, ticks=1):
    """The first film frame that shows the game `ticks` ticks after a tick drawn first on `frame` (1 tick = 1.2
    frames; the module draws an event on the first frame at or after its time): frame + 2 for one tick."""
    return int(math.ceil(float(frame) + ticks * TICK - 1e-6))


def grow_up(chick, adult, frame, since=None):
    """The chick becomes the adult ON `frame` (AgeableMob.setAge crossing 0): the chick is gone, the adult (hidden
    from `since`, default the film's start) stands on its spot with its yaw. Returns the frame. Under a lava ceiling
    it burns ONE TICK LATER (AgeableMob.aiStep runs LivingEntity.aiStep, whose applyEffectsFromBlocks met the lava
    with the baby's box, before it ages): cook(adult, next_tick(frame)); it stands unburnt on the frames between."""
    f = int(round(frame))
    pos, yaw = chick.pos_at(f), chick.yaw_at(f)
    adult._gone.append((-10 ** 6 if since is None else int(since), True))
    adult._sync()
    adult.place(f, pos, yaw)
    chick._gone.append((f, True))
    chick._sync()
    return f


def feed(player, chick, frame, camera=None, seed=0, glow=None, reach=None):
    """The player uses chicken food on the chick ON `frame`: his arm swings (the use swing), and the 10 green
    sparkles of AgeableMob follow from the next tick, one every 4 ticks, at getRandomY() + 0.5 (fx.emit lifts by
    1.0: they are emitted from the feet 0.5 lower). reach = a Cooker.reach() dict: ValueError when not ok.
    Returns the bursts."""
    if reach is not None and not reach["ok"]:
        raise ValueError("%s cannot reach %s on frame %d: %.2f from his eye (3.0 allowed)%s" % (
            player.name, chick.name, int(frame), reach["distance"],
            "" if reach["blocked"] is None else ", the pick ray stops at the block %s" % (reach["blocked"],)))
    f0 = int(round(frame))
    fx.arm_swings(player, [f0])
    out = []
    n = FEED_SPARKLES[0] // FEED_SPARKLES[1]
    for k in range(n):
        f = int(round(f0 + (1 + FEED_SPARKLES[1] * k) * TICK))
        at = chick.pos_at(f) - Vector((0.0, 0.0, 1.0 - FEED_LIFT))
        b = fx.emit("happy_villager", at, f, camera=camera, count=1, seed=seed * 97 + k, glow=glow,
                    size=getattr(chick, "size", CHICK_BOX))
        animals._lit_from_behind(b.objects)
        out.append(b)
    chick.bursts.extend(out)
    return out


# ----------------------------------------------------------------------------------------------------
# FIRE: the burning entity, the lava tick and the cooked drop
# ----------------------------------------------------------------------------------------------------
def flame_quads(width, height):
    """FlameFeatureRenderer.prepare in blocks: [(half width, bottom, top, toward the camera, sprite index 0 | 1,
    mirrored)] for an entity box width x height."""
    k_w, step, shrink, back, off, per = FLAME
    s = width * k_w
    h = height / s
    half, y, z = 0.5, 0.0, 0.0
    z0 = (off - int(h) * per)
    out = []
    i = 0
    while h > 0.0:
        out.append((half * s, y * s, (y + k_w) * s, (z0 + z) * s, i % 2, (i // 2) % 2 != 0))
        h -= step
        y += step
        half *= shrink
        z -= back
        i += 1
    return out


def _flame_material(texture, index):
    """Full-bright cut-out material of one image of block/fire_0 / fire_1 (cached)."""
    name = "chickenfarm/%s#%02d" % (texture.split("/")[-1], index)
    mat = bpy.data.materials.get(name)
    if mat is not None:
        return mat
    img = mc.image_from_array(name, fixtures._strip_frame(texture, index))
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    N, Lk = nt.nodes.new, nt.links.new
    out = N("ShaderNodeOutputMaterial")
    tex = N("ShaderNodeTexImage")
    tex.image = img
    tex.interpolation = "Closest"
    tex.extension = "EXTEND"
    em = N("ShaderNodeEmission")
    em.inputs["Strength"].default_value = FLAME_EMISSION
    Lk(tex.outputs["Color"], em.inputs["Color"])
    clear = N("ShaderNodeBsdfTransparent")
    gt = N("ShaderNodeMath")
    gt.operation = "GREATER_THAN"
    gt.inputs[1].default_value = 0.1
    Lk(tex.outputs["Alpha"], gt.inputs[0])
    mix = N("ShaderNodeMixShader")
    Lk(gt.outputs[0], mix.inputs[0])
    Lk(clear.outputs[0], mix.inputs[1])
    Lk(em.outputs[0], mix.inputs[2])
    Lk(mix.outputs[0], out.inputs["Surface"])
    try:
        mat.cycles.emission_sampling = "NONE"
    except (AttributeError, TypeError):
        pass
    mat["mc_texture"] = texture
    return mat


def _flame_mesh(texture, index, quad):
    """One flame quad (object space: x across, -y toward the camera, z up) showing image `index` of `texture`."""
    half, lo, hi, toward, _sprite, mirrored = quad
    name = "cf_flame_%s_%02d_%.4f_%.4f_%.4f_%.4f%s" % (texture.split("/")[-1], index, half, lo, hi, toward,
                                                       "_m" if mirrored else "")
    me = bpy.data.meshes.get(name)
    if me is not None:
        return me
    me = bpy.data.meshes.new(name)
    y = -toward
    me.from_pydata([(-half, y, lo), (half, y, lo), (half, y, hi), (-half, y, hi)], [], [(0, 1, 2, 3)])
    ua, ub = (1.0, 0.0) if mirrored else (0.0, 1.0)
    layer = me.uv_layers.new(name="UVMap")
    layer.data.foreach_set("uv", [ua, 0.0, ub, 0.0, ub, 1.0, ua, 1.0])
    me.materials.append(_flame_material(texture, index))
    me.update()
    return me


class Flames:
    """The fire overlay of one burning entity: .target, .frame_start, .frame_end, .quads (flame_quads),
    .objects [(object, quad index, image index)]; rekey() rewrites their visibility (done on target.show())."""

    def __init__(self, target, f0, f1, quads, objects):
        self.target, self.frame_start, self.frame_end = target, f0, f1
        self.quads, self.objects = quads, objects
        self.schedules = {}

    def image_at(self, texture, frame):
        """Which image of `texture` the game's atlas shows at `frame` (1 tick each, as fixtures.texture_schedule)."""
        period, sched = self.schedules[texture]
        return sched[(int(frame) - 1) % period]

    def rekey(self):
        """Visible on [frame_start, frame_end) while its image is the one shown and the target is shown."""
        f0, f1 = self.frame_start, self.frame_end
        for ob, i, k in self.objects:
            tex = FLAME_SPRITES[self.quads[i][4]]
            events = [(f, f < f1 and self.image_at(tex, f) == k and _shown_at(self.target, f)) for f in range(f0, f1 + 1)]
            keep = [events[0]] + [e for a, e in zip(events, events[1:]) if a[1] != e[1]]
            mobs._visibility_curve(ob, keep, before=False)


def burn(target, frame_start, frame_end, camera=None, size=None, collection=None):
    """The flames on a burning entity from frame_start to frame_end (exclusive): see the module docstring."""
    f0, f1 = int(round(frame_start)), int(round(frame_end))
    if f1 <= f0:
        raise ValueError("burn(): frame_end %d is not after frame_start %d" % (f1, f0))
    w, h = size if size is not None else getattr(target, "size", HEN_BOX)
    quads = flame_quads(w, h)
    col = fx._collection(collection)
    cams = fx._camera_arg(camera)
    root = getattr(target, "root", None)
    fl = Flames(target, f0, f1, quads, [])
    for tex in FLAME_SPRITES:
        _n, order, ticks = fixtures.animation_of(tex)
        fl.schedules[tex] = fixtures.texture_schedule(order, ticks)
    for i, q in enumerate(quads):
        tex = FLAME_SPRITES[q[4]]
        used = sorted({fl.image_at(tex, f) for f in range(f0, f1)})
        for k in used:
            ob = bpy.data.objects.new(_unique("cf_flame_%s_%d_%d_%d" % (getattr(target, "name", "x"), f0, i, k)),
                                      _flame_mesh(tex, k, q))
            col.objects.link(ob)
            if root is not None:
                con = ob.constraints.new("COPY_LOCATION")
                con.name = "cf_follow"
                con.target = root
            else:
                ob.location = ch._vec3(target)
            con = ob.constraints.new("COPY_ROTATION")
            con.name = "cf_face"
            con.target = cams
            con.use_x = con.use_y = False
            ob.visible_shadow = False
            ob.hide_render = ob.hide_viewport = True
            fl.objects.append((ob, i, k))
    if root is not None and hasattr(target, "show"):
        flames = target.__dict__.setdefault("_cf_flames", [])
        flames.append(fl)
        if "_cf_show" not in target.__dict__:
            inner = target.show

            def show(frame, visible=True):
                """The target's own show(), and its flames with it."""
                out = inner(frame, visible)
                for x in target._cf_flames:
                    x.rekey()
                return out

            target._cf_show = inner
            target.show = show
    fl.rekey()
    return fl


def _toss_track(start, velocity, ticks, slot=None):
    """ItemEntity in the air for `ticks` ticks (gravity 0.04, x 0.98), kept inside the slot's walls."""
    p = Vector(start)
    v = Vector(velocity)
    out = [p.copy()]
    for _t in range(ticks):
        v.z -= ITEM_GRAVITY
        p = p + v
        if slot is not None:
            q = slot.inside_slot(p)
            if abs(q.x - p.x) > 1e-9:
                v.x = 0.0
            if abs(q.y - p.y) > 1e-9:
                v.y = 0.0
            p = Vector((q.x, q.y, p.z))
        v *= ITEM_DRAG
        out.append(p.copy())
    return out


def cook(adult, frame, camera=None, feathers=0, seed=0, hopper=None, ceiling=None, village=None, stage=None,
         shot=None, slot=None):
    """The lava tick of a grown chicken: see the module docstring (FIRE, DEATH AND THE COOKED DROP)."""
    f = int(round(frame))
    feathers = int(feathers)
    if not 0 <= feathers <= 2:
        raise ValueError("entities/chicken drops 0, 1 or 2 feathers, not %d" % feathers)
    feet = adult.pos_at(f)
    if ceiling is None:
        ceiling = feet.z + SLAB_TOP                           # the slab design: the lava half a block over the feet
    gone = adult.die(f, camera=camera, knockback=False, village=village, seed=seed)
    flames = burn(adult, f, gone, camera=camera)
    loot = ["feather"] * feathers + ["cooked_chicken"]        # pool order: feathers, then the meat
    drops, chest_gets, burnt = [], [], []
    idle = hopper is not None and hopper._free_at <= f + 1e-6
    r = _rng(seed, f, 61)
    for j, item_id in enumerate(loot):
        if j == 0 and idle:                                   # taken the same tick: never drawn
            hopper.busy(f)
            hopper.takes.append((f, item_id))
            chest_gets.append(item_id)
            drops.append((item_id, None, True))
            continue
        vel = ((r.random() * 2.0 - 1.0) * ITEM_TOSS[0], (r.random() * 2.0 - 1.0) * ITEM_TOSS[0], ITEM_TOSS[1])
        track = _toss_track(feet, vel, 12, slot)
        lit = next((t for t, p in enumerate(track) if p.z + ITEM_BOX > ceiling + 1e-9), None)
        if lit is None:
            raise ValueError("a drop at z %.2f never reaches the lava at %.2f: is this chicken under the lava?"
                             % (feet.z, ceiling))
        dead = lit + int(math.ceil(ITEM_HEALTH / LAVA_DAMAGE)) - 1    # 5 health, 4 a tick: gone on the 2nd lava tick
        it = mobs.make_dropped_item(item_id, seed=seed * 17 + j, name="%s_%s_%d" % (adult.name, item_id, f))
        it.drop(f, feet, velocity=vel)
        keys = [(f + t * TICK, p) for t, p in enumerate(track[:dead + 1])]
        for i in range(3):
            ch._segment(it.root, "location", i, [(tt, pp[i], "LINEAR") for tt, pp in keys], "LINEAR")
        g = int(math.ceil(f + dead * TICK - 1e-6))
        it.animate(f, g)
        it.pick_up(g)
        burn(it, int(math.ceil(f + lit * TICK - 1e-6)), g, camera=camera, size=(ITEM_BOX, ITEM_BOX))
        it.track, it.ignite_tick, it.gone_tick = track[:dead + 1], lit, dead
        drops.append((item_id, it, False))
        burnt.append(item_id)
    drawn = [d[1] for d in drops if d[1] is not None]
    _cast(stage, shot, drawn)
    return dict(frame=f, gone=gone, flames=flames, drops=drops, chest_gets=chest_gets, burnt=burnt)


# ----------------------------------------------------------------------------------------------------
# PARTICLES: item crumbs (egg break, eating) and dispenser smoke
# ----------------------------------------------------------------------------------------------------
def item_burst(item_id, frame, points, velocities, camera=None, village=None, glow=0.0, seed=0, collection=None):
    """ITEM particles of an item (BreakingItemParticle), one per (point, velocity): see the module docstring."""
    burst = fx.Burst("item_" + item_id, int(math.floor(frame)))
    cams = fx._camera_arg(camera)
    col = fx._collection(collection)
    solids = fx._Solids(village) if village is not None else None
    tex = mc.item_texture(item_id)
    mat = fx._particle_material(tex, colour=1.0, glow=glow)
    for i, (p, va) in enumerate(zip(points, velocities)):
        rng = _rng(seed, int(frame * 10), i, 4021)
        v = fx._base_velocity(rng, (0.0, 0.0, 0.0)) * 0.1 + np.array(tuple(va), dtype=np.float64)
        life = int(4.0 / (rng.random() * 0.9 + 0.1))
        quad = 0.1 * (rng.random() * 0.5 + 0.5) * 2.0 / 2.0
        uo, vo = rng.random() * 3.0, rng.random() * 3.0
        path = fx._simulate(tuple(p), v, life, ITEM_PARTICLE_GRAVITY, ITEM_PARTICLE_FRICTION, solids, 0.2, rng)
        mesh = fx._quad_mesh("cf_item_%s_%d" % (item_id, len(burst.objects)),
                             ((uo + 1.0) / 4.0, uo / 4.0, vo / 4.0, (vo + 1.0) / 4.0), mat)
        fx._particle_object(burst, "cf_item_%s_%d_%d" % (item_id, int(frame), i), mesh, path, float(frame), quad, cams,
                            col)
        burst.particles[-1]["life_ticks"] = life
    animals._lit_from_behind(burst.objects)
    return burst


def smoke_puff(point, direction, frame, camera=None, seed=0, village=None, collection=None):
    """The dispenser's smoke (level event 2000) at the face whose centre is `point`, facing `direction`."""
    burst = fx.Burst("smoke", int(frame))
    cams = fx._camera_arg(camera)
    col = fx._collection(collection)
    solids = fx._Solids(village) if village is not None else None
    d = Vector(direction).normalized()
    dx, dy, dz = (int(round(c)) for c in d)
    centre = Vector(point) - d * 0.5                          # the block's centre
    rng = _rng(seed, int(frame), 2000)
    n_spr = len(SMOKE_SPRITES)
    for i in range(SMOKE["count"]):
        speed = rng.random() * SMOKE["speed"][1] + SMOKE["speed"][0]
        # MC: x + dx 0.6 + 0.5 + dx 0.01 + (r - 0.5) dz 0.5 ...: Blender (x, y = -z_mc, z = y_mc)
        off = Vector(((rng.random() - 0.5) * abs(dy) * SMOKE["spread"], (rng.random() - 0.5) * abs(dx) * SMOKE["spread"],
                      (rng.random() - 0.5) * abs(dz) * SMOKE["spread"]))
        if dz:                                                # a vertical face: the spread is the two horizontals
            off = Vector(((rng.random() - 0.5) * SMOKE["spread"], (rng.random() - 0.5) * SMOKE["spread"], 0.0))
        p = centre + d * SMOKE["out"] + off
        given = np.array((dx * speed + rng.normal() * SMOKE["jitter"], dy * speed + rng.normal() * SMOKE["jitter"],
                          dz * speed + rng.normal() * SMOKE["jitter"]))
        v = fx._base_velocity(rng, (0.0, 0.0, 0.0)) * SMOKE["scale"] + given
        grey = round(float(rng.random()) * SMOKE["colour"] * 20.0) / 20.0
        quad = 0.1 * (rng.random() * 0.5 + 0.5) * 2.0 * SMOKE["quad"]
        life = max(1, int(SMOKE["life"] / (rng.random() * 0.8 + 0.2)))
        path = fx._simulate(tuple(p), v, life, SMOKE["gravity"] * 0.04, SMOKE["friction"], solids, 0.2, rng)
        n = len(path) - 1
        for k in range(n_spr):                                # SpriteSet.get(age, lifetime): age x 7 / lifetime
            a0 = -(-k * life // (n_spr - 1))
            a1 = min(n, -(-(k + 1) * life // (n_spr - 1)) - 1)
            if a1 < a0:
                continue
            first = int(math.ceil(frame + a0 * TICK - 1e-6))
            last = int(math.ceil(frame + (a1 + 1) * TICK - 1e-6))
            if a0 == 0:
                first = int(frame)
            if last <= first:
                continue
            ob = fx._particle_object(burst, "cf_smoke_%d_%d_%d" % (int(frame), i, k),
                                     animals._puff_mesh(SMOKE_SPRITES[k], max(grey, 0.02), 0.0), path, float(frame),
                                     quad, cams, col)
            for pn in ("hide_render", "hide_viewport"):
                fx._write(ob, pn, 0, [first - 1, first, last], [1.0, 0.0, 1.0], "CONSTANT")
            burst.particles[-1].update(first=first, last=last)
    burst.frame_end = max([burst.frame] + [q["last"] - 1 for q in burst.particles])
    animals._lit_from_behind(burst.objects)
    return burst


def _look_frame(player, frame):
    """(left, forward-with-pitch basis helpers): horizontal forward, left, pitch down (radians) at `frame`."""
    d = player.look_vector(frame)
    fh = Vector((d.x, d.y, 0.0))
    if fh.length < 1e-9:
        yaw = player.yaw_at(frame)
        fh = Vector((math.sin(yaw), -math.cos(yaw), 0.0))
    fh.normalize()
    left = Vector((-fh.y, fh.x, 0.0))
    pitch = math.asin(max(-1.0, min(1.0, -d.z)))
    return fh, left, pitch


def _rot_local(fh, left, pitch, x, y, z):
    """MC Vec3(x, y, z).xRot(-pitch).yRot(-yaw) in Blender: x = to the left, y = up, z = forward."""
    a = -pitch
    up = y * math.cos(a) + z * math.sin(a)
    fwd = z * math.cos(a) - y * math.sin(a)
    return left * x + fh * fwd + Vector((0.0, 0.0, up))


def eat_crumbs(player, frame_start, item="cooked_chicken", camera=None, ticks=EAT_TICKS, village=None, seed=0,
               glow=0.2):
    """The crumbs of eating (Consumable): see the module docstring. Returns the bursts."""
    f0 = float(frame_start)
    out = []
    plan = [(t, CRUMBS_PER[0]) for t in CRUMB_TICKS if t < ticks] + [(ticks, CRUMBS_PER[1])]
    for j, (t, count) in enumerate(plan):
        f = f0 + t * TICK
        fi = int(math.floor(f))
        eye = player.eye_point(fi)
        fh, left, pitch = _look_frame(player, fi)
        rng = _rng(seed, int(f0), j, 5)
        pts, vels = [], []
        for _i in range(count):
            vel = _rot_local(fh, left, pitch, (rng.random() - 0.5) * 0.1, rng.random() * 0.1 + 0.1, 0.0)
            vel.z += 0.05
            pos = eye + _rot_local(fh, left, pitch, (rng.random() - 0.5) * 0.3, -rng.random() * 0.6 - 0.3, 0.6)
            pts.append(pos)
            vels.append(vel)
        out.append(item_burst(item, f, pts, vels, camera=camera, village=village, glow=glow, seed=seed * 13 + j))
    return out


def consume(player, frame_start, item="cooked_chicken", camera=None, village=None, seed=0, glow=0.2):
    """The player eats the item in his right hand from frame_start (Consumable: 32 ticks = 38.4 frames): players'
    eat gesture, eat_crumbs (5 at use ticks 8-28, 16 on the last bite) and the hand EMPTY from the first frame after
    the last bite (player.hold(None, frame=...): the item is used up; without it a held item stays in his hand, and
    shows again at the next shot's start). Returns dict(bursts, last_bite (frame of the 16 crumbs), empty)."""
    f0 = int(round(frame_start))
    empty = int(math.ceil(f0 + EAT_TICKS * TICK - 1e-6))
    player.eat(f0)
    bursts = eat_crumbs(player, f0, item=item, camera=camera, village=village, seed=seed, glow=glow)
    player.hold(None, frame=empty)
    return dict(bursts=bursts, last_bite=bursts[-1].frame, empty=empty)


# ----------------------------------------------------------------------------------------------------
# THE FARMER: Steve with a short beard
# ----------------------------------------------------------------------------------------------------
STEVE_HAIR = ((8, 8), (9, 8), (10, 8), (8, 9), (1, 8), (5, 8))     # steve.png texels whose colours are his hair
STEVE_DARK_SKIN = ((11, 13), (10, 14))                             # 6a4030 (under the nose), 492510 (mouth corner)


def beard_cells(style="short"):
    """{layer: [(u, v)]} of the beard on the 64 x 64 sheet's head (base layer coordinates): see the module docstring."""
    if style == "short":
        face = [(u, 15) for u in range(8, 16)] + [(8, 14), (9, 14), (14, 14), (15, 14), (8, 13), (15, 13)]
        right = [(u, 15) for u in range(1, 8)] + [(u, 14) for u in range(4, 8)] + [(6, 13), (7, 13)]
        left = [(u, 15) for u in range(16, 23)] + [(u, 14) for u in range(16, 20)] + [(16, 13), (17, 13)]
        under = [(u, v) for u in range(16, 24) for v in (5, 6, 7)]
        return {"base": face + right + left + under}
    if style == "stubble":
        face = [(u, 15) for u in range(8, 16)] + [(8, 14), (15, 14)]
        right = [(u, 15) for u in range(5, 8)]
        left = [(u, 15) for u in range(16, 19)]
        under = [(u, 7) for u in range(16, 24)]
        return {"base": face + right + left + under}
    raise ValueError("beard style is 'short' or 'stubble', not %r" % (style,))


MOUTH = ((10, 14), (11, 14), (12, 14), (13, 14))                   # kept: the lips and their dark corners


def beard_sheet(style="short", seed=7, layer="base"):
    """(key, 64 x 64 x 4 uint8) steve.png (both layers composited, as players.skin_sheet) with the beard, in memory.
    layer = 'base' | 'overlay' (the hat layer, 0.5 px proud) | 'both'."""
    if layer not in ("base", "overlay", "both"):
        raise ValueError("beard layer is base / overlay / both, not %r" % (layer,))
    _key, sheet, _mask = players.skin_sheet("steve")
    out = sheet.copy()
    cells = beard_cells(style)["base"]
    if style == "stubble":
        palette = [tuple(int(c) for c in sheet[v, u, :3]) for u, v in STEVE_DARK_SKIN]
    else:
        palette = [tuple(int(c) for c in sheet[v, u, :3]) for u, v in STEVE_HAIR]
    r = _rng(seed, 211)
    for u, v in cells:
        if (u, v) in MOUTH:
            continue
        col = palette[int(r.integers(0, len(palette)))]
        if layer in ("base", "both"):
            out[v, u, :3] = col
            out[v, u, 3] = 255
        if layer in ("overlay", "both"):
            out[v, u + 32, :3] = col                         # the hat layer: the same box at texOffs(32, 0)
            out[v, u + 32, 3] = 255
    return "steve_beard_%s_%s_wide" % (style, layer), out


def make_farmer(name="farmer", style="short", layer="base", seed=7, collection=None):
    """The farmer: the game's Steve with a short beard, built through players' own factory steps (see the docstring)."""
    key, sheet = beard_sheet(style, seed=seed, layer=layer)
    spec = players._player_spec(False)
    col = ch._collection(collection)
    parts = ch._build_rig(name, spec, sheet, players._skin_material(key, sheet, None, 0.0), col)
    p = players.Player(name, parts, spec, "steve", False, col)
    p.beard = (style, layer)
    return p


def add_farmer(st, name="farmer", **kw):
    """The bearded farmer registered with a films.lookdev.Stage (built on first use; Player.film = st.film)."""
    p = st.cast.get(name)
    if p is None:
        p = st.cast[name] = make_farmer(name, **kw)
        p.film = getattr(st, "film", None)
    return p


# ----------------------------------------------------------------------------------------------------
# THE SIGN
# ----------------------------------------------------------------------------------------------------
def sign_canvas(lines):
    """96 x 48 font px RGBA (row 0 = the board's top edge): the sign's 4 lines in black, centred as the game does."""
    from . import captions

    font = captions.load_font()
    canvas = np.zeros((48, 96, 4), dtype=np.uint8)
    for i, text in enumerate(list(lines)[:4]):
        if not text:
            continue
        m = font.mask(text)
        width = font.text_width(text) + (1 if text[-1] in font.glyphs else 0)     # Font.width: advances summed
        x0 = 48 + int(-width / 2.0)                          # Java int division toward zero
        y0 = 4 + SIGN_LINE * i                               # line i at i x 10 - 20 around the text centre (24)
        h, w = m.shape
        for yy in range(h):
            for xx in range(w):
                if m[yy, xx] and 0 <= y0 + yy < 48 and 0 <= x0 + xx < 96:
                    canvas[y0 + yy, x0 + xx] = (0, 0, 0, 255)
    return canvas


def sign_text(where, cell, facing="south", lines=("", "Lava", "Chicken", ""), name=None, frame=None, collection=None):
    """The text of a standing sign at `cell` whose front faces `facing`: see the module docstring. Returns the quad."""
    from . import pix

    if facing not in SIGN_ROTATION:
        raise ValueError("a sign faces north / east / south / west, not %r" % (facing,))
    try:
        _world, coll, _v, _b = fixtures._where(where)
    except TypeError:
        coll = None
    coll = collection or coll or fx._collection()
    name = _unique(name or "sign_text_%d_%d_%d" % tuple(int(c) for c in cell))
    canvas = sign_canvas(lines)
    img = mc.image_from_array("chickenfarm/" + name, canvas)
    mat = pix.pixel_material("chickenfarm_sign_" + name, img, alpha="CLIP", roughness=0.95)
    # the board in the cell (MC model px): x 0..16, y 9.333..17.333, front at z 8.667; the text plane at z = 8 +
    # 16 x 0.0467 for rotation 0 (facing south = Blender -Y); the sign turns clockwise seen from above
    zt = 8.0 + 16.0 * SIGN_TEXT_OFFSET[2]
    corners = [(0.0, 9.3333, zt), (16.0, 9.3333, zt), (16.0, 17.3333, zt), (0.0, 17.3333, zt)]
    ang = -math.radians(SIGN_ROTATION[facing] * 22.5)
    ca, sa = math.cos(ang), math.sin(ang)
    verts = []
    for x, y, z in corners:
        bx, by, bz = (x - 8.0) / 16.0, -(z - 8.0) / 16.0, y / 16.0          # MC px -> Blender, about the centre
        verts.append((bx * ca - by * sa + 0.5, bx * sa + by * ca + 0.5, bz))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], [(0, 1, 2, 3)])
    layer = me.uv_layers.new(name="UVMap")
    layer.data.foreach_set("uv", [0.0, 0.0, 1.0, 0.0, 1.0, 1.0, 0.0, 1.0])
    me.materials.append(mat)
    me.update()
    ob = bpy.data.objects.new(name, me)
    coll.objects.link(ob)
    ob.location = (float(cell[0]), float(cell[1]), float(cell[2]))
    ob.visible_shadow = False
    if frame is not None:
        mobs._visibility_curve(ob, [(int(frame), True)], before=False)
    return ob


# ----------------------------------------------------------------------------------------------------
# self-test: numbers
# ----------------------------------------------------------------------------------------------------
def _proof_site(scene, length=4, tube=3, room=True, bounce=False):
    """A stand-alone set (fixtures.site) with the cooker, a room in front of it and a lantern: what the proof
    stills and the numeric checks use. Returns (site, Cooker)."""
    from . import props

    coll = bpy.data.collections.new("cf_set")
    scene.collection.children.link(coll)
    site = fixtures.site(coll)
    site.lantern_lights, site.yaws, site.objects = [], {}, []
    w = site.world
    L = length
    # the room (local front = -y here: dispenser at the origin, facing east, front south)
    if room:
        w.fill(-3, -6, -3, L + 3, 3, -2, "stone")                        # bedrock of the set
        w.fill(-3, -6, -1, L + 3, -2, -1, "stone_bricks")               # the room's floor (top at z 0)
        w.fill(-3, -6, 3, L + 3, 3, 3, "stone_bricks")                  # the room's ceiling
        w.fill(-3, -6, 0, -3, -2, 2, "stone_bricks")                    # side walls
        w.fill(L + 3, -6, 0, L + 3, -2, 2, "stone_bricks")
        w.fill(-3, -7, -1, L + 3, -7, 3, "stone_bricks")                # the room's front wall
        w.fill(-2, -1, -1, -1, 1, 2, "stone")                           # earth beside the tube
        w.set(L + 1, -3, 2, "lantern", {"hanging": "true", "waterlogged": "false"})
    res = cooker(site, (0, 0, 0), facing="east", front="south", length=L, tube=tube, coop=1, name="cooker",
                 bounce=bounce)
    w.build(coll, "cf_world")
    ck = finish(site, "cooker")
    if room:
        lamp = props.make_light("lantern", coll)
        lamp.location = (L + 1.5, -2.5, 2.45)
        lamp["group"] = "cooker"
        site.lantern_lights.append(lamp)
    del res
    return site, ck


def _check():
    """Numbers only. Returns the number of failed checks."""
    from . import quick

    bad = []

    def ok(label, cond, detail=""):
        print("[chickenfarm] %s %s%s" % ("ok  " if cond else "FAIL", label, (" (%s)" % detail) if detail else ""))
        if not cond:
            bad.append(label)

    # ---- the boxes (local heights, the slab cell's bottom = 0)
    chick_top = SLAB_TOP + CHICK_BOX[1]
    hen_top = SLAB_TOP + HEN_BOX[1]
    bowl_top = HOPPER_BOWL + CHICK_BOX[1]
    ok("a chick on the slab ends under the lava (0.9 < 1.0)", chick_top < 1.0, "%.4f" % chick_top)
    ok("a grown chicken on the slab reaches into the lava (1.2 > 1.0)", hen_top > 1.0, "%.4f" % hen_top)
    ok("a chick in a hopper bowl reaches into a lava cell above (1.0875): the brief's design burns chicks",
       bowl_top > 1.0, "%.4f" % bowl_top)
    ok("with the lava two cells up a grown chicken in a bowl stays clear (1.3875 < 2.0)",
       HOPPER_BOWL + HEN_BOX[1] < 2.0, "%.4f" % (HOPPER_BOWL + HEN_BOX[1]))

    scene = quick.reset()
    quick.setup(scene, res=(270, 480), samples=1)
    site, ck = _proof_site(scene)
    w = site.world
    F = ck.frame

    # ---- the machine as built
    ok("the dispenser faces the slot (east)", w.get(*F.cell(0, 0, 0)) == ("dispenser", {"facing": "east", "triggered":
                                                                                       "false"}))
    ok("4 slabs, 4 lava cells, 4 glass blocks, 4 signs", all(len(ck.cells[r]) == 4 for r in ("slab", "lava", "glass",
                                                                                             "sign")))
    ok("the collection line ends in the chest: collect_1-3 east, collect_4 south, feed south, chest below the room "
       "floor", [ck.hoppers["collect_%d" % u].facing for u in range(1, 5)] == ["east"] * 3 + ["south"]
       and ck.hoppers["feed"].facing == "south" and ck.chest.cells[0] == F.cell(4, -2, -1))
    ok("the tube: 3 hoppers down over the dispenser, Mom's on top flush with the coop",
       [ck.hoppers["tube_%d" % k].facing for k in (1, 2, 3)] == ["down"] * 3)
    # no flammable block next to (or over) the lava: LavaFluid.randomTick
    near = []
    for c in ck.cells["lava"]:
        for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1)):
            n = (c[0] + d[0], c[1] + d[1], c[2] + d[2])
            for nn in (n, (n[0], n[1], n[2] + 1)):
                bid = w.block_id(*nn) or ""
                if bid.endswith(FLAMMABLE) and not bid.endswith("_sign") and "slab" not in bid:
                    near.append((nn, bid))
    ok("no flammable block beside or over the lava (the signs stand under stone: no air over them)", not near,
       "%s" % near[:3])
    over_signs = [w.block_id(c[0], c[1], c[2] + 1) for c in ck.cells["sign"]]
    ok("stone over every sign (the lava's random fire tick finds no empty cell next to them)",
       all(b == "stone" for b in over_signs), "%s" % over_signs)
    # glass nudge: no glass face lies in a neighbour's boundary plane
    coplanar = []
    for c, ob in ck.glass.items():
        for poly in ob.data.polygons:
            vs = [Vector(ob.location) + ob.data.vertices[i].co for i in poly.vertices]
            for axis in range(3):
                vals = {round(v_[axis], 6) for v_ in vs}
                if len(vals) == 1:
                    val = vals.pop()
                    if abs(val - round(val)) < 1e-6:
                        n = list(c)
                        n[axis] += 1 if val > c[axis] + 0.5 else -1
                        nid = w.block_id(*n)
                        if nid not in (None, "glass") and not w.is_full_cube(*n):
                            coplanar.append((c, axis, nid))
    ok("no glass face in the plane of a slab / hopper / sign face (moved 0.002 in: bug 1)", not coplanar,
       "%s" % coplanar[:3])
    ok("the lava draws its underside (the chicks' ceiling)", any(
        any(abs((o.matrix_world @ v_.co).z - (F.o[2] + 1.001)) < 2e-3 for v_ in o.data.vertices)
        for o in ck.lava.objects if o.type == "MESH"))
    ok("the lava's lights: one down onto the slot (no shadows), one toward the room, one on the sign boards, one on "
       "the glass row's room faces (no shadows)",
       len(ck.lava.lights) == 4 and abs((ck.lava.lights[0].rotation_euler.to_matrix() @ Vector((0, 0, -1))).z + 1) < 1e-6
       and abs((ck.lava.lights[1].rotation_euler.to_matrix() @ Vector((0, 0, -1))).y + 1) < 1e-6
       and abs((ck.lava.lights[3].rotation_euler.to_matrix() @ Vector((0, 0, -1))).y - 1) < 1e-6
       and not ck.lava.lights[0].data.use_shadow and not ck.lava.lights[3].data.use_shadow)
    ok("bounce=False is the default: the lava's own texture lights nothing diffusely",
       all(not o.visible_diffuse for o in ck.lava.objects if o.type == "MESH"))
    ok("the glass culls its back faces as the game does (every glass material is the 'culled' copy) and casts no "
       "shadow or occlusion (no black texel mirror on the slab fronts)",
       all(sl.material is not None and sl.material.get("mc_backface_culled") for ob in ck.glass.values()
           for sl in ob.material_slots)
       and all(not ob.visible_shadow and not ob.visible_diffuse for ob in ck.glass.values()))
    ok("the back fill exists, shadowless, facing the slot, and is off until from_behind()",
       ck.back_fill is not None and ck.back_fill.hide_render and not ck.back_fill.data.use_shadow
       and abs((ck.back_fill.rotation_euler.to_matrix() @ Vector((0, 0, -1))).y + 1) < 1e-6)
    ok("cutaways cooker_back / _end / _west / _glass meshed", all(site.cutaways.get("cooker_" + k) for k in
                                                                  ("back", "end", "west", "glass")))

    # ---- the egg's flight (the game's numbers)
    f = ck.flight((0.0, 0.0, 0.0))
    ok("no spread, length 4: the egg breaks on the FLOOR at local u 3.50 in tick 3", f["hit"] == "floor" and f["k"] == 3
       and abs(f["point_local"].x - 3.503) < 0.01, "%s u %.3f k %d" % (f["hit"], f["point_local"].x, f["k"]))
    short = Cooker.__new__(Cooker)
    short.frame, short.length, short.wall_u = F, 2, 3.0
    f2 = short.flight((0.0, 0.0, 0.0))
    ok("no spread, a 2-long room: the end wall in tick 2 at z 0.53", f2["hit"] == "wall" and f2["k"] == 2
       and abs(f2["point_local"].z - 0.531) < 0.005, "%s k %d z %.3f" % (f2["hit"], f2["k"], f2["point_local"].z))
    sp = ck.hero_spread()
    fh = ck.flight(sp)
    ok("the hero spread is within the game's triangle and hits the end wall at z 0.56 in tick 4",
       abs(sp[2]) <= EGG_SPREAD and fh["hit"] == "wall" and abs(fh["point_local"].z - 0.56) < 1e-3 and fh["k"] == 4,
       "sz %.4f k %d z %.3f" % (sp[2], fh["k"], fh["point_local"].z))
    share = ck.wall_chance(4000)
    ok("about a fifth of the game's eggs reach the end wall of a 4-long slot", 0.17 < share < 0.25, "%.3f" % share)

    # ---- a Stage-free film: fire, hatch, grow, cook, eat
    from . import shots

    film = shots.Film(scene, fps=24)
    s = film.shot("t", 0.0, 30.0)
    s.move((2.5, -4.0, 0.8), (2.5, 0.5, 0.6))
    hen = make_chicken("t_hen")
    hen.place(1, ck.anchors["cooker_hen_center"], 0.0)
    egg = ck.lay(hen, 20, seed=1)
    seen = egg.gone - 20
    rise = max(p[2] for _t, p in egg.track) - ck.hen_z
    ok("lay(): the egg is drawn while the hopper is busy, at most 8 ticks (9.6 frames), and rises 0.2-0.5", egg is not
       None and 0 < seen <= 9.6 and 0.2 < rise < 0.5, "%d frames, rise %.2f" % (seen, rise))
    ok("lay(busy_since=False): an idle hopper takes the egg unseen", ck.lay(hen, 200, busy_since=False) is None)
    ok("route(): Mom's hopper to the dispenser = 3 hops x 8 ticks", ck.route(100) == 100 + int(math.ceil(3 * 8 * TICK)))
    others = [make_chicken("t_c%d" % i, baby=True) for i in range(3)]
    for i, c in enumerate(others):
        c.place(1, ck.chick_spot(i + 1, "front" if i % 2 == 0 else "back"), F.yaw(0, -1))
    me = make_chicken("t_me", baby=True)
    me.place(1, ck.chick_spot(4, "middle"), 0.0)          # placed earlier: fire() hides it until it hatches
    r = ck.fire(60, chick=me, others=others, camera=s, seed=2)
    ok("fire(): the hero egg reaches the wall past the chicks parked off its line", r["hit"] == "wall"
       and r["frame_hit"] == 60 + int(math.ceil(4 * TICK)), "%s on %d" % (r["hit"], r["frame_hit"]))
    scene.frame_set(r["frame_hit"] - 1)
    egg_vis = not r["sprite"].hide_render
    scene.frame_set(r["frame_hit"])
    egg_gone = r["sprite"].hide_render
    scene.frame_set(59)
    before = r["sprite"].hide_render
    ok("the egg is hidden before launch and from the hit frame on, seen in between", before and egg_vis and egg_gone)
    mp = [m.data for m in me.mesh_parts()]
    scene.frame_set(r["frame_hit"] - 1)
    hid = all(o.hide_render for o in me.mesh_parts())
    scene.frame_set(r["frame_hit"] + 1)
    shown = not any(o.hide_render for o in me.mesh_parts())
    del mp
    ok("the newborn is not there before the hit frame and is there after", hid and shown)
    pl = F.local(me.pos_at(r["frame_hit"]))
    ok("it stands half its width out of the wall, facing back toward the dispenser",
       abs(pl.x - (ck.wall_u - 0.15)) < 1e-6 and abs(math.sin(me.yaw_at(r["frame_hit"]) - F.yaw(-1, 0))) < 1e-6,
       "u %.3f yaw %.1f" % (pl.x, math.degrees(me.yaw_at(r["frame_hit"]))))
    land = F.local(me.pos_at(r["frame_hit"] + 12))
    ok("... ON the slab from the hit frame (centre at the egg point, kept 0.2 over the slab: feet max(0.5, z - 0.2))",
       abs(pl.z - SLAB_TOP) < 1e-6 and abs(land.z - SLAB_TOP) < 1e-6, "z %.4f then %.4f" % (pl.z, land.z))
    ps = r["burst"].particles
    ok("the break: 8 egg particles, half-size 0.05-0.1, 4-40 ticks", len(ps) == 8 and all(0.05 - 1e-9 <= q["size"] <= 0.1 +
                                                                                       1e-9 and 4 <= q["life_ticks"]
                                                                                       <= 40 for q in ps))
    ok("the smoke: 10 particles at the mouth", r["smoke"] is not None and len({q["object"].name.rsplit("_", 1)[0]
                                                                                for q in r["smoke"].particles}) == 10)
    hx = make_chicken("t_x", baby=True)
    rx = ck.fire(300, chick=hx, spread=(0.0, 0.0, 0.1), camera=s)
    fx_ = [F.local(hx.pos_at(rx["frame_hit"] + d)).z for d in (0, 12)]
    ok("a high wall hit (sz 0.1 of the game's +-0.103: z 0.74) hatches its chick clear of the lava: feet 0.54, top "
       "0.94, then a 0.04 fall onto the slab", rx["hit"] == "wall" and abs(fx_[0] - 0.54) < 0.005
       and fx_[0] + CHICK_BOX[1] < 1.0 and abs(fx_[1] - SLAB_TOP) < 1e-3, "feet %.3f -> %.3f" % tuple(fx_))
    rr = _rng(9, 77)
    tops = []
    for _i in range(3000):
        fl_ = ck.flight(tuple(_triangle(rr, EGG_SPREAD) for _k in range(3)))
        feet_ = ck.hatch_spot(fl_["point_local"])
        if feet_ is not None:
            tops.append(feet_.z + CHICK_BOX[1])
    ok("no egg of the game hatches a chick into the lava in this slot (3000 spreads: every newborn's top < 1.0)",
       len(tops) == 3000 and max(tops) < 1.0, "highest top %.3f" % max(tops))
    ok("hatch_spot: no free place within the chick's own size around the egg point -> no chick (the game's loop "
       "stops)", ck.hatch_spot(Vector((3.5, 0.5, 0.2))) is None
       and abs(ck.hatch_spot(Vector((3.5, 0.5, 0.5))).z - SLAB_TOP) < 1e-9)
    mid = make_chicken("t_mid", baby=True)
    mid.place(1, ck.chick_spot(2, "middle"), 0.0)
    try:
        ck.fire(400, chick=None, hatch=0, others=[mid], camera=s)
        ok("strict: an egg that meets a chick on its line is refused", False)
    except ValueError:
        ok("strict: an egg that meets a chick on its line is refused", True)
    drift = make_chicken("t_drift", baby=True)
    drift.place(1, F.point(4.5, 0.27, SLAB_TOP), 0.0)                  # drifted 0.05 from the _front anchor
    anchor = make_chicken("t_anchor", baby=True)
    anchor.place(1, ck.chick_spot(4, "front"), 0.0)
    fd = ck.flight(ck.hero_spread(), others=[drift], frame=400)
    fa = ck.flight(ck.hero_spread(), others=[anchor], frame=400)
    ok("margin: in tick 4 the egg meets a chick whose centre is 0.23 off its line (margin (4 - 2) / 20 = 0.1); the "
       "_front / _back anchors (0.28 off) stay clear", fd["hit"] == "chick:t_drift" and fd["k"] == 4
       and fa["hit"] == "wall", "%s k %d; anchor: %s" % (fd["hit"], fd["k"], fa["hit"]))
    # grow up and cook
    gary = make_chicken("t_gary", baby=True, variant="warm")
    gary.place(1, ck.chick_spot(1, "back"), F.yaw(0, -1))
    big = make_chicken("t_gary_big", variant="warm")
    grow_up(gary, big, 500)
    scene.frame_set(499)
    a = (not any(o.hide_render for o in gary.mesh_parts()), all(o.hide_render for o in big.mesh_parts()))
    scene.frame_set(500)
    b_ = (all(o.hide_render for o in gary.mesh_parts()), not any(o.hide_render for o in big.mesh_parts()))
    ok("grow_up: frame - 1 only the chick, on the frame only the adult", a == (True, True) and b_ == (True, True),
       "%s %s" % (a, b_))
    lava_f = next_tick(500)
    c0 = ck.cook(big, lava_f, camera=s, feathers=0)
    ok("the grown hen meets the lava one tick after she grows: next_tick(500) = 502 (frames 500-501 upright, unburnt)",
       lava_f == 502 and c0["frame"] == 502, "%d" % lava_f)
    ok("cook(feathers=0): the cooked chicken goes into the hopper on the death tick, nothing drawn",
       c0["chest_gets"] == ["cooked_chicken"] and all(d[1] is None for d in c0["drops"]) and c0["gone"] == 526)
    q = [x[:4] for x in c0["flames"].quads]
    want = [(0.28, 0.0, 0.784, 0.1568), (0.252, 0.252, 1.036, 0.14), (0.2268, 0.504, 1.288, 0.1232)]
    ok("the flames on a chicken: 3 quads 0.56 / 0.504 / 0.454 wide, bottoms 0 / 0.252 / 0.504, top 1.288",
       len(q) == 3 and all(all(abs(x - y) < 1e-3 for x, y in zip(a_, b2)) for a_, b2 in zip(q, want)),
       "%s" % [tuple(round(x, 4) for x in t) for t in q])
    ok("an item (0.25 x 0.25) burns with 2 quads", len(flame_quads(0.25, 0.25)) == 2)
    scene.frame_set(501)
    pre = all(o.hide_render for o, _i, _k in c0["flames"].objects)
    scene.frame_set(512)
    mid_vis = sum(1 for o, _i, _k in c0["flames"].objects if not o.hide_render)
    scene.frame_set(526)
    post = all(o.hide_render for o, _i, _k in c0["flames"].objects)
    ok("flames: none before the lava tick, one image per quad while burning, none once it is gone",
       pre and mid_vis == 3 and post, "%s %d %s" % (pre, mid_vis, post))
    big2 = make_chicken("t_big2")
    big2.place(600, ck.chick_spot(3, "back"), 0.0)
    ck.hoppers["collect_3"]._free_at = 0.0
    c1 = ck.cook(big2, 610, camera=s, feathers=1, seed=4)
    it = [d[1] for d in c1["drops"] if d[1] is not None]
    ok("cook(feathers=1): the feather goes into the hopper, the cooked chicken pops into the lava and burns",
       c1["chest_gets"] == ["feather"] and c1["burnt"] == ["cooked_chicken"] and len(it) == 1)
    # the tip-over side and the cameras behind the slot
    probe = make_chicken("t_tip")
    sides = []
    for want in ("end", "dispenser", "front", "back"):
        probe.place(640 + len(sides), ck.chick_spot(2, "middle"), ck.tip_yaw(want))
        sides.append(ck.tip_side(probe, 640 + len(sides))[1])
    ok("tip_yaw(side): a dying chicken turned so tips to that side (animals' die(): to its left)",
       sides == ["end", "dispenser", "front", "back"], "%s" % sides)
    back_hen = make_chicken("t_back_hen")
    back_hen.place(650, ck.chick_spot(2, "middle"), ck.tip_yaw("back"))
    ck.cook(back_hen, 652, camera=s)                                    # nobody films it from behind yet: fine
    import types
    fake_st = types.SimpleNamespace(see_through=lambda shot, cut: None)
    try:
        ck.from_behind(fake_st, s)
        refused = False
    except ValueError:
        refused = True
    scene.frame_set(100)
    fill_on = not ck.back_fill.hide_render
    scene.frame_set(s.frame_end + 1)
    fill_off = ck.back_fill.hide_render
    ok("from_behind(): the back fill is on for that shot only, and a hen that tips into the back wall in it is "
       "refused", refused and fill_on and fill_off, "refused %s, on %s, off after %s" % (refused, fill_on, fill_off))
    ck._behind[:] = []
    ck.cooked[:] = [c_ for c_ in ck.cooked if c_["name"] != "t_back_hen"]
    if it:
        tr = it[0].track
        ok("... its box top crosses the lava's underside on its 2nd tick and it is gone on the 3rd",
           it[0].ignite_tick == 2 and it[0].gone_tick == 3 and tr[1].z + ITEM_BOX < ck.ceiling_z < tr[2].z + ITEM_BOX,
           "ignite %d gone %d tops %s" % (it[0].ignite_tick, it[0].gone_tick, [round(p.z + ITEM_BOX - ck.floor_z + 0.5,
                                                                                    3) for p in tr]))
    # ---- feeding and reach
    farmer = make_farmer("t_farmer")
    farmer.place(700, ck.anchors["cooker_window_2"], ck.yaws["cooker_window_2"])
    near_chick = make_chicken("t_near", baby=True)
    near_chick.place(700, F.point(2.9, 0.22, SLAB_TOP), 0.0)        # right behind the glass, behind the gap
    far_chick = make_chicken("t_far", baby=True)
    far_chick.place(700, F.point(2.9, 0.78, SLAB_TOP), 0.0)          # at the back, behind the gap he reaches into
    back_off = make_farmer("t_farmer_back")
    back_off.place(700, Vector(ck.anchors["cooker_window_2"]) + F.vec(0, -1.0), ck.yaws["cooker_window_2"])
    rn, rf = ck.reach(back_off, near_chick, 700), ck.reach(farmer, far_chick, 700)
    ok("reach: a step back from the window the glass stops the pick ray to a chick right behind it", not rn["ok"]
       and rn["blocked"] is not None and rn["distance"] < REACH, "%.2f %s" % (rn["distance"], rn["blocked"]))
    ok("reach: a chick at the back of the slot is reachable over the glass, between the sign posts", rf["ok"],
       "%.2f %s" % (rf["distance"], rf["blocked"]))
    bursts = ck.feed(farmer, far_chick, 710, camera=s, seed=1)
    zs = [bb.particles[0]["pos"][0][2] - ck.floor_z for bb in bursts]
    tips = sum(1 for bb in bursts if bb.particles[0]["pos"][0][2] - bb.particles[0]["size"] < ck.ceiling_z)
    ok("feed: 10 sparkles, one every 4 ticks, centres 0.5-0.9 over the chick's feet (in the lava block); some quads "
       "reach below its underside (their lower tips show, as in the game)", len(bursts) == 10
       and all(0.5 - 1e-6 <= z_ <= 0.9 + 1e-6 for z_ in zs) and bursts[1].frame - bursts[0].frame in (4, 5)
       and 0 < tips < 10, "%s; %d of 10 reach under the ceiling" % ([round(z_, 2) for z_ in zs[:4]], tips))
    # ---- eating
    farmer.hold("cooked_chicken", frame=800)
    farmer.eat(804, 842)
    cr = eat_crumbs(farmer, 804, camera=s, seed=3)
    counts = [len(bb.particles) for bb in cr]
    starts = [bb.frame for bb in cr]
    ok("eat_crumbs: 5 crumbs at use ticks 8, 12 ... 28 and 16 at tick 32", counts == [5] * 6 + [16]
       and starts == [int(math.floor(804 + t * TICK)) for t in CRUMB_TICKS + (32,)], "%s %s" % (counts, starts))
    eye = farmer.eye_point(int(804 + 8 * TICK))
    first = [p["pos"][0] for p in cr[0].particles]
    ok("... from in front of his face, 0.3-0.9 under his eyes", all(-0.95 <= p[2] - eye.z <= -0.25 for p in first),
       "%s" % [round(p[2] - eye.z, 2) for p in first])
    eater = make_farmer("t_eater")
    eater.place(900, ck.anchors["cooker_chest_stand"], ck.yaws["cooker_chest_stand"])
    eater.hold("cooked_chicken", frame=900)
    con = consume(eater, 904, camera=s, seed=4)
    ok("consume(): 32 ticks of eating, the last bite (16 crumbs) on 942, the hand empty from 943 (used up)",
       con["last_bite"] == 942 and con["empty"] == 943 and eater.holding_at("right", 942) == "cooked_chicken"
       and eater.holding_at("right", 943) is None, "%s %s" % (con["last_bite"], con["empty"]))
    # ---- the beard
    _k, plain, _m = players.skin_sheet("steve")
    key, bearded = beard_sheet("short")
    changed = {(int(u), int(v)) for v, u in zip(*np.nonzero(np.any(plain != bearded, axis=2)))}
    cells = set(beard_cells("short")["base"]) - set(MOUTH)
    hair = {tuple(int(c) for c in plain[v, u, :3]) for u, v in STEVE_HAIR}
    ok("the beard changes only beard texels, all in Steve's own hair browns; mouth, eyes, hair, shirt untouched",
       changed <= cells and all(tuple(int(c) for c in bearded[v, u, :3]) in hair for u, v in changed)
       and all(tuple(bearded[v, u]) == tuple(plain[v, u]) for u, v in MOUTH), "%d texels" % len(changed))
    ok("the farmer's skin material is recognised as Steve's (cast_player_...)",
       farmer.meshes[0].data.materials[0].name.startswith("cast_player_steve_beard"))
    # ---- the sign text
    canvas = sign_canvas(("", "Lava", "Chicken", ""))
    rows = np.nonzero(canvas[..., 3].any(axis=1))[0]
    cols = np.nonzero(canvas[..., 3].any(axis=0))[0]
    ok("sign text: lines 2 and 3 in rows 14-31 of 48, centred (font px)", rows.min() >= 14 and rows.max() <= 31
       and abs((cols.min() + cols.max()) / 2.0 - 47.5) <= 1.0, "rows %d-%d cols %d-%d" % (rows.min(), rows.max(),
                                                                                         cols.min(), cols.max()))
    scene.frame_set(1)
    print("[chickenfarm] %s (%d checks failed)" % ("OK" if not bad else "FAILED", len(bad)))
    return len(bad)


# ----------------------------------------------------------------------------------------------------
# self-test: proof stills through films.lookdev.Stage
# ----------------------------------------------------------------------------------------------------
UNDER = {"under": dict(preset="dusk", az=187.0, el=5.0, key=0.0, ambient=0.0, bloom=1.3, grade="neutral", haze=0.0)}
_PROOF = {}                                          # the last proof film built: film, stage, cooker, site (tools)
GOLD = {"gold": dict(preset="golden", az=62.0, el=27.0, bloom=1.0, grade="warm")}
STILLS = ("room", "below", "fire", "hatch", "burn", "drop", "eat", "feed", "farmer", "below_bounce")


def _stage(scene, site, skies):
    """A films.lookdev Stage on the proof site (its sky built), and its Film."""
    from films.lookdev import Stage
    from . import look, shots

    look.setup_render(scene, res=(540, 960), samples=16, threads=2, motion_blur=True)
    film = shots.Film(scene, fps=24)
    st = Stage(scene, film, site, skies=skies, sky=next(iter(skies)))
    return st, film


def _proof_cooker(scene, bounce=False):
    """The cooker proof film (under sky): returns {still name: frame}."""
    site, ck = _proof_site(scene, bounce=bounce)
    st, film = _stage(scene, site, UNDER)
    F = ck.frame
    A = ck.anchors
    ck.register(st)
    chicks = [add_chicken(st, "ck_a", baby=True), add_chicken(st, "ck_b", baby=True)]
    gary = add_chicken(st, "gary", baby=True, variant="warm")
    gary_big = add_chicken(st, "gary_big", variant="warm")
    big2 = add_chicken(st, "hen_b")
    me = add_chicken(st, "me", baby=True)
    farmer = add_farmer(st, "farmer")
    hens = [add_chicken(st, "mom"), add_chicken(st, "hen_w", variant="warm")]
    frames = {}
    torches = dict(scale=1.0, groups={"cooker": 1.0})

    def common(s):
        st.use(s, ck.chest, ck.lava)
        st.lights(s, **torches)

    def park(f):
        gary.place(f, ck.chick_spot(1, "back"), F.yaw(0, -1) + 0.4)
        chicks[0].place(f, ck.chick_spot(2, "front"), F.yaw(0, -1) - 0.5)
        chicks[1].place(f, ck.chick_spot(3, "back"), F.yaw(-1, 0))
        for h, a in zip(hens, ("cooker_hen_center", "cooker_hen_front_1_center")):
            h.place(f, A[a], F.yaw(0, -1))

    # room: from the room, chick height, through the glass (the side view; the sign above the chest)
    s = st.shot("room", 1.0)
    park(s.frame_start)
    me.place(s.frame_start, ck.chick_spot(4, "front"), F.yaw(0, -1) + 0.3)
    s.lens(24, 5.6)
    s.move(F.point(3.7, -3.2, 0.62), F.point(3.7, 0.3, 1.0))
    s.focus(F.point(3.7, 0.0, 0.9))
    st.use(s, gary, me, *chicks)
    st.use(s, *hens)
    common(s)
    frames["room"] = s.frame_start + 12
    # below: inside the slot, behind the back wall (see-through), low, looking up along the ceiling
    s = st.shot("below", 1.0)
    park(s.frame_start)
    me.place(s.frame_start, ck.chick_spot(3, "front"), F.yaw(1, 0) - 0.6)
    s.lens(18, 8.0)
    s.move(F.point(4.97, 0.62, 0.66), F.point(1.2, 0.5, 1.02))
    s.focus(F.point(3.5, 0.4, 0.8))
    st.see_through(s, "cooker_end")
    st.use(s, gary, me, *chicks)
    common(s)
    frames["below"] = s.frame_start + 12
    # fire: from behind the back wall (see-through) at the dispenser end: the mouth, the smoke, the egg in flight
    s = st.shot("fire", 1.0)
    park(s.frame_start)
    s.lens(24, 8.0)
    s.move(F.point(4.97, 0.5, 0.74), F.point(1.0, 0.5, 0.66))      # in the end wall (see-through), down the slot
    s.focus(F.point(1.93, 0.5, 0.75))                                 # the egg on the still's frame
    st.see_through(s, "cooker_end")
    r = ck.fire(s.frame_start + 6, hatch=0, others=[gary] + chicks, camera=s, seed=3, shot=s)
    st.use(s, gary, *chicks)
    common(s)
    frames["fire"] = max(r["first_visible"], r["frame_launch"] + 2)
    # hatch: the next egg, seen at the end wall: the burst and the newborn
    s = st.shot("hatch", 1.0)
    fx.stop_particles(s.frame_start)
    park(s.frame_start)
    s.lens(30, 8.0)
    s.move(F.point(4.25, 1.55, 0.7), F.point(4.9, 0.45, 0.6))
    s.focus(F.point(4.85, 0.5, 0.6))
    ck.from_behind(st, s)                                             # see-through back wall + the back fill
    r = ck.fire(s.frame_start + 4, chick=me, others=[gary] + chicks, camera=s, seed=5, shot=s)
    st.use(s, gary, me, *chicks)
    common(s)
    frames["hatch"] = r["frame_hit"] + 5
    # burn: Gary grows up and cooks, seen from the room (camera locked)
    s = st.shot("burn", 2.0)
    fx.stop_particles(s.frame_start)
    gary.place(s.frame_start, ck.chick_spot(1, "middle"), ck.tip_yaw("end") + 0.35)   # faces the room: tips along
    me.place(s.frame_start, ck.chick_spot(4, "front"), F.yaw(-1, 0))                  # the slot, not into a wall
    s.lens(35, 5.6)
    s.move(F.point(1.6, -2.6, 1.0), F.point(1.5, 0.5, 0.95))
    s.focus(F.point(1.5, 0.5, 0.8))
    grown = grow_up(gary, gary_big, s.frame_start + 4)
    c = ck.cook(gary_big, next_tick(grown), camera=s, feathers=0, seed=1)        # one tick after she grows
    st.use(s, gary, gary_big, me)
    common(s)
    frames["burn"] = c["frame"] + 7
    # drop: a hen with a feather in her loot: the cooked chicken pops into the lava, burning
    s = st.shot("drop", 1.5)
    fx.stop_particles(s.frame_start)
    big2.place(s.frame_start, ck.chick_spot(2, "middle"), F.yaw(0, -1))
    s.lens(50, 4.0)
    s.move(F.point(2.75, -1.7, 0.74), F.point(2.5, 0.4, 0.78))
    s.focus(F.point(2.5, 0.31, 0.85))
    c2 = ck.cook(big2, s.frame_start + 4, camera=s, feathers=1, seed=6, stage=st, shot=s)    # seed 6: tossed toward
    #                                                                       the lens, in front of the hen's own flames
    st.use(s, big2)
    common(s)
    it = [d[1] for d in c2["drops"] if d[1] is not None][0]
    frames["drop"] = int(math.ceil(s.frame_start + 4 + it.ignite_tick * TICK - 1e-6)) - 1    # the tick before the lava
    # eat: the farmer at the chest takes the cooked chicken and eats it (seen from his right, a little behind)
    s = st.shot("eat", 3.0)
    fx.stop_particles(s.frame_start)
    f0 = s.frame_start
    farmer.place(f0, A["cooker_chest_stand"], ck.yaws["cooker_chest_stand"])
    farmer.look_at(f0, F.point(4.5, -2.0, -0.2), ease=0)
    t = ck.take(farmer, f0 + 4)
    stand = Vector(A["cooker_chest_stand"])
    farmer.look_at(t["hold"] + 3, F.point(4.0, -0.6, 1.7), ease=6)     # up at the slot, the lava his key light
    consume(farmer, t["hold"] + 6, camera=s, village=site, seed=5)    # gesture, crumbs, the hand empty after
    s.lens(45, 4.0)                                                    # three-quarter front, from his left: the face,
    s.move(stand + F.vec(-1.45, 1.35, 1.62), stand + F.vec(0.05, 0.05, 1.42))     # the beard, the crumbs in front
    s.focus(stand + F.vec(0.0, 0.2, 1.55))
    st.use(s, farmer)
    st.use(s, ck.lava)
    st.lights(s, **torches)
    frames["eat"] = t["hold"] + 6 + int(round(17 * TICK))
    # feed (beat 8's camera): from INSIDE the slot, its front half at slab height, looking up and out through the
    # glass between two sign posts at the farmer feeding the chick at the back (the glass's top bar runs along the
    # lava's front edge, below his face; from the back of the slot that edge cuts him at the chest)
    s = st.shot("feed", 1.5)
    fx.stop_particles(s.frame_start)
    f0 = s.frame_start
    win = Vector(A["cooker_window_2"])
    farmer.place(f0, win, ck.yaws["cooker_window_2"])
    gary.place(f0, ck.chick_spot(3, "back"), F.yaw(0, -1) - 0.4)
    chicks[0].place(f0, F.point(2.55, 0.22, SLAB_TOP), F.yaw(0, -1) + 0.3)     # at the glass beside the lens: in a
    chicks[1].place(f0, F.point(3.75, 0.22, SLAB_TOP), F.yaw(0, -1) - 0.2)     # tall frame looking up they are out
    farmer.look_at(f0, gary.pos_at(f0) + Vector((0.0, 0.0, 0.3)), ease=0)
    animals.hand_item(farmer, "wheat_seeds", f0, s.frame_end + 1)
    ck.feed(farmer, gary, f0 + 6, camera=s, seed=2)
    s.lens(24, 5.6)
    s.move(F.point(3.25, 0.45, 0.56), F.point(3.0, -1.15, 1.5))
    s.focus(F.point(3.0, -1.15, 1.6))
    st.use(s, farmer, gary, *chicks)
    common(s)
    frames["feed"] = f0 + 5                                            # the tick before the swing: his face clear
    st.finish()
    _PROOF.update(film=film, stage=st, cooker=ck, site=site)
    return frames


def _proof_farmer(scene):
    """The farmer proof film (golden sky, a grass floor): returns {still name: frame} for three camera distances."""
    coll = bpy.data.collections.new("cf_meadow")
    scene.collection.children.link(coll)
    site = fixtures.site(coll)
    site.lantern_lights, site.yaws, site.objects = [], {}, []
    site.world.fill(-8, -8, -1, 8, 8, -1, "grass_block")
    site.world.build(coll, "cf_meadow")
    st, film = _stage(scene, site, GOLD)
    farmer = add_farmer(st, "farmer")
    frames = {}
    # he faces east; the lens looks west at him from the east: the look-dev sun (azimuth 62, north-north-east) is
    # 118 degrees off the lens axis and lights his left cheek (the contract's 60-120 degrees for modelling)
    for name, dist in (("close", 1.9), ("medium", 4.6), ("wide", 9.6)):   # head ~60 %, ~25 %, ~12 % of the width
        s = st.shot("farmer_" + name, 0.5)
        cam = Vector((dist, -0.25 * dist, 1.62))
        farmer.place(s.frame_start, (0.0, 0.0, 0.0), math.radians(70.0))
        farmer.look_at(s.frame_start, cam, ease=0)
        s.lens(50, 2.8)
        s.move(tuple(cam), (0.0, 0.0, 1.64 - 0.12 * (dist > 3) - 0.25 * (dist > 6)))
        s.focus((0.0, 0.0, 1.64))
        st.use(s, farmer)
        frames["farmer_" + name] = s.frame_start + 4
    st.finish()
    return frames


def _render(scene, name, frame):
    """Render one frame of the proof film to out/test/chickenfarm_<name>.png."""
    import os

    from . import quick

    scene.frame_set(int(frame))
    os.makedirs(quick.TEST_DIR, exist_ok=True)
    path = os.path.join(quick.TEST_DIR, "chickenfarm_%s.png" % name)
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("[chickenfarm] wrote %s (frame %d)" % (path, frame))
    return path


def _farmer_sheet(paths):
    """The three farmer stills side by side at phone size (360 x 640 each): out/test/chickenfarm_farmer.png."""
    import os

    from PIL import Image

    from . import quick

    ims = [Image.open(p).convert("RGB").resize((360, 640), Image.LANCZOS) for p in paths]
    sheet = Image.new("RGB", (360 * len(ims) + 8 * (len(ims) - 1), 640), (20, 20, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (i * 368, 0))
    out = os.path.join(quick.TEST_DIR, "chickenfarm_farmer.png")
    sheet.save(out)
    print("[chickenfarm] wrote %s" % out)
    return out


def _stills(names):
    """Render the named proof stills (see STILLS)."""
    from . import quick

    names = list(names)
    unknown = [n for n in names if n not in STILLS]
    if unknown:
        raise SystemExit("unknown still(s) %s; use %s" % (unknown, ", ".join(STILLS)))
    if any(n not in ("farmer", "below_bounce") for n in names):
        scene = quick.reset()
        frames = _proof_cooker(scene)
        for n in names:
            if n not in ("farmer", "below_bounce"):
                _render(scene, n, frames[n])
    if "below_bounce" in names:                       # cooker(bounce=True): the lava texture lights diffusely too
        scene = quick.reset()
        frames = _proof_cooker(scene, bounce=True)
        _render(scene, "below_bounce", frames["below"])
    if "farmer" in names:
        scene = quick.reset()
        frames = _proof_farmer(scene)
        paths = [_render(scene, k, frames[k]) for k in ("farmer_close", "farmer_medium", "farmer_wide")]
        _farmer_sheet(paths)


def _palette(names):
    """tools.palette_check on proof stills already rendered (the scene is built again, nothing is rendered)."""
    import os

    from tools import palette_check as pc

    from . import quick

    failed = 0
    cook = [n for n in names if n not in ("farmer", "below_bounce")]
    groups = []
    if cook:
        groups.append((_proof_cooker, cook))
    if "below_bounce" in names:
        groups.append((lambda sc: dict(below_bounce=_proof_cooker(sc, bounce=True)["below"]), ["below_bounce"]))
    if "farmer" in names:
        groups.append((_proof_farmer, ["farmer_close", "farmer_medium", "farmer_wide"]))
    for build, todo in groups:
        scene = quick.reset()
        frames = build(scene)
        for n in todo:
            scene.camera = next(s.camera for s in _films(scene) if s.frame_start <= frames[n] <= s.frame_end)
            scene.frame_set(frames[n])
            rec = pc.probe(scene)
            path = os.path.join(quick.TEST_DIR, "chickenfarm_%s.png" % n)
            failed += pc.print_report("chickenfarm_" + n, pc.evaluate(rec, path))
    return failed


def _films(scene):
    """Every shots.Shot camera of the scene's films (for _palette): objects named cam_<shot> with their range."""
    import types

    out = []
    for m in scene.timeline_markers:
        if m.name.startswith("shot_") and m.camera is not None:
            out.append(m)
    out.sort(key=lambda m: m.frame)
    shots = []
    for i, m in enumerate(out):
        end = out[i + 1].frame - 1 if i + 1 < len(out) else scene.frame_end
        shots.append(types.SimpleNamespace(camera=m.camera, frame_start=m.frame, frame_end=end))
    return shots


def _selftest(argv):
    """`$BPY -m engine.chickenfarm` (numbers), `... stills NAME ...` (proof stills) or `... palette NAME ...`."""
    import sys

    if argv and argv[0] == "stills":
        _stills(argv[1:])
        return 0
    if argv and argv[0] == "palette":
        return 1 if _palette(argv[1:]) else 0
    n = _check()
    sys.stdout.flush()
    return 1 if n else 0


if __name__ == "__main__":
    import sys

    sys.exit(_selftest(sys.argv[1:]))
