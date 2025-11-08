import datetime
import random

# 1) PocketCompass
class PocketCompass:
    """
    A simple handheld compass.
    Attributes (7):
      - cid, brand, bearing_deg, declination_deg, has_battery, last_calibrated, locked
    Methods (3+):
      - calibrate(), point_to(target_deg), status()
    """
    def __init__(self, cid, brand, bearing_deg, declination_deg, has_battery, last_calibrated, locked):
        self.cid = cid
        self.brand = brand
        self.bearing_deg = float(bearing_deg) % 360
        self.declination_deg = float(declination_deg)
        self.has_battery = bool(has_battery)
        self.last_calibrated = last_calibrated
        self.locked = bool(locked)

    def calibrate(self):
        self.last_calibrated = datetime.datetime.now()
        return f"{self.cid} calibrated at {self.last_calibrated.isoformat()}"

    def point_to(self, target_deg):
        if self.locked:
            return f"{self.cid} is locked — cannot change bearing."
        self.bearing_deg = float(target_deg) % 360
        return f"{self.cid} now points to {self.bearing_deg}° (declination {self.declination_deg}°)"

    def status(self):
        return {
            "cid": self.cid,
            "brand": self.brand,
            "bearing_deg": self.bearing_deg,
            "declination_deg": self.declination_deg,
            "battery": self.has_battery,
            "last_calibrated": self.last_calibrated,
            "locked": self.locked
        }


# 2) TeaBlend
class TeaBlend:
    """
    A small tea-blend descriptor.
    Attributes (7):
      - name, origin, tea_type, flavor_notes, caffeine_mg_per_100ml, weight_g, roast_level
    Methods:
      - brew(volume_ml, minutes), describe(), adjust_weight(delta_g)
    """
    def __init__(self, name, origin, tea_type, flavor_notes, caffeine_mg_per_100ml, weight_g, roast_level):
        self.name = name
        self.origin = origin
        self.tea_type = tea_type
        self.flavor_notes = list(flavor_notes)
        self.caffeine_mg_per_100ml = float(caffeine_mg_per_100ml)
        self.weight_g = float(weight_g)
        self.roast_level = roast_level  # e.g., 'light', 'medium', 'dark'

    def brew(self, volume_ml=200, minutes=3):
        # simple formula: strength is proportional to weight and minutes
        strength = (self.weight_g / 2.0) * (minutes / 3.0) * (volume_ml / 200.0)
        caffeine = (self.caffeine_mg_per_100ml * volume_ml) / 100.0 * (strength / (self.weight_g/2.0 + 1e-6))
        return {"strength_index": round(strength, 3), "estimated_caffeine_mg": round(caffeine, 3)}

    def describe(self):
        return f"{self.name} ({self.tea_type}) from {self.origin}: notes={', '.join(self.flavor_notes)}, roast={self.roast_level}"

    def adjust_weight(self, delta_g):
        self.weight_g += float(delta_g)
        return round(self.weight_g, 3)


# 3) SeedPacket
class SeedPacket:
    """
    Simple gardening seed packet
    Attributes (7):
      - pid, species, germ_rate_pct, seed_count, pack_date, shelf_life_days, preferred_depth_mm
    Methods:
      - sow(count), expected_germinants(count), is_still_good(check_date)
    """
    def __init__(self, pid, species, germ_rate_pct, seed_count, pack_date, shelf_life_days, preferred_depth_mm):
        self.pid = pid
        self.species = species
        self.germ_rate_pct = float(germ_rate_pct)  # 0-100
        self.seed_count = int(seed_count)
        self.pack_date = pack_date  # date object
        self.shelf_life_days = int(shelf_life_days)
        self.preferred_depth_mm = float(preferred_depth_mm)

    def sow(self, count=1):
        count = min(count, self.seed_count)
        self.seed_count -= count
        expected = round(count * (self.germ_rate_pct / 100.0))
        return {"sown": count, "expected_germinants": expected, "remaining_seeds": self.seed_count}

    def expected_germinants(self, count=1):
        return round(min(count, self.seed_count) * (self.germ_rate_pct / 100.0), 2)

    def is_still_good(self, check_date=None):
        if check_date is None:
            check_date = datetime.date.today()
        days_elapsed = (check_date - self.pack_date).days
        return {"days_elapsed": days_elapsed, "within_shelf_life": days_elapsed <= self.shelf_life_days}


# 4) StickyNotePad (base class)
class StickyNotePad:
    """
    Simple sticky-note pad
    Attributes (7):
      - pad_id, color, sheet_count, sheet_width_mm, sheet_height_mm, adhesive_strength, created_date
    Methods:
      - add_note(text), remove_note(index), peek(index)
    """
    def __init__(self, pad_id, color, sheet_count, sheet_width_mm, sheet_height_mm, adhesive_strength, created_date):
        self.pad_id = pad_id
        self.color = color
        self.sheet_count = int(sheet_count)
        self.sheet_width_mm = float(sheet_width_mm)
        self.sheet_height_mm = float(sheet_height_mm)
        self.adhesive_strength = float(adhesive_strength)  # 0.0 - 1.0
        self.created_date = created_date
        self._notes = []

    def add_note(self, text):
        if self.sheet_count <= 0:
            return "no sheets left"
        self._notes.append(text)
        self.sheet_count -= 1
        return {"added": text, "remaining_sheets": self.sheet_count}

    def remove_note(self, index=-1):
        if not self._notes:
            return "no notes"
        try:
            note = self._notes.pop(index)
            return {"removed": note, "remaining_notes": len(self._notes)}
        except IndexError:
            return "invalid index"

    def peek(self, index=0):
        if not self._notes:
            return None
        try:
            return self._notes[index]
        except IndexError:
            return None


# 5) IndexedStickyNotePad (inherits StickyNotePad)
class IndexedStickyNotePad(StickyNotePad):
    """
    Inherits StickyNotePad; keeps a simple keyword index mapping.
    Attributes (7):
      - pad_id, color, sheet_count, sheet_width_mm, sheet_height_mm, adhesive_strength, index_map
    Methods:
      - add_note (overrides to accept tags), find_notes(tag), summary()
    """
    def __init__(self, pad_id, color, sheet_count, sheet_width_mm, sheet_height_mm, adhesive_strength, index_map=None):
        created_date = datetime.date.today()
        super().__init__(pad_id, color, sheet_count, sheet_width_mm, sheet_height_mm, adhesive_strength, created_date)
        # index_map: tag -> list of note indices
        self.index_map = index_map if index_map is not None else {}

    def add_note(self, text, tags=None):
        if self.sheet_count <= 0:
            return "no sheets left"
        self._notes.append(text)
        idx = len(self._notes) - 1
        if tags:
            for t in tags:
                self.index_map.setdefault(t, []).append(idx)
        self.sheet_count -= 1
        return {"added": text, "index": idx, "tags": tags or [], "remaining_sheets": self.sheet_count}

    def find_notes(self, tag):
        indices = self.index_map.get(tag, [])
        return [self._notes[i] for i in indices]

    def summary(self):
        return {"pad_id": self.pad_id, "color": self.color, "notes_count": len(self._notes), "indexed_tags": list(self.index_map.keys())}


# --- Demo: create objects (3+ per class) and run methods ---
if __name__ == "__main__":
    print("\n--- PocketCompass examples ---")
    pc1 = PocketCompass("PC-01", "Nordic", 10, 0.5, True, datetime.datetime(2025,1,1), False)
    pc2 = PocketCompass("PC-02", "TrailMate", 180, 1.2, False, datetime.datetime(2024,12,12), True)
    pc3 = PocketCompass("PC-03", "MiniWay", 270, 0.0, True, datetime.datetime(2025,6,5), False)
    for pc in (pc1, pc2, pc3):
        print(pc.status())
        print(" calibrate ->", pc.calibrate())
        print(" point_to 90 ->", pc.point_to(90))

    print("\n--- TeaBlend examples ---")
    tb1 = TeaBlend("Sunrise Earl", "Kenya", "Black", ["malty", "citrus"], 40, 4.0, "medium")
    tb2 = TeaBlend("Forest Mist", "China", "Green", ["vegetal","floral"], 20, 3.0, "light")
    tb3 = TeaBlend("Herbal Zing", "Local", "Herbal", ["mint","ginger"], 0, 5.0, "none")
    for tb in (tb1, tb2, tb3):
        print(tb.describe())
        print(" brew 250ml 4min ->", tb.brew(250, 4))
        print(" adjust weight +1g ->", tb.adjust_weight(1))

    print("\n--- SeedPacket examples ---")
    pd1 = datetime.date(2025, 3, 1)
    pd2 = datetime.date(2024, 9, 15)
    pd3 = datetime.date(2025, 5, 20)
    sp1 = SeedPacket("S-01", "Carrot", 85, 100, pd1, 365, 5)
    sp2 = SeedPacket("S-02", "Basil", 70, 50, pd2, 180, 3)
    sp3 = SeedPacket("S-03", "Sunflower", 90, 30, pd3, 540, 20)
    for sp in (sp1, sp2, sp3):
        print({"id": sp.pid, "species": sp.species, "seeds_left": sp.seed_count})
        print(" sow 10 ->", sp.sow(10))
        print(" is_still_good ->", sp.is_still_good())

    print("\n--- StickyNotePad examples ---")
    sn1 = StickyNotePad("SN-A", "yellow", 10, 76, 76, 0.8, datetime.date(2025,1,1))
    sn2 = StickyNotePad("SN-B", "pink", 5, 50, 75, 0.6, datetime.date(2025,2,2))
    sn3 = StickyNotePad("SN-C", "blue", 0, 76, 76, 0.9, datetime.date(2025,3,3))
    for sn in (sn1, sn2, sn3):
        print(sn.add_note("Buy milk"))
        print(sn.add_note("Call Alex"))
        print(" peek 0 ->", sn.peek(0))
        print(" remove ->", sn.remove_note())

    print("\n--- IndexedStickyNotePad examples (inherits) ---")
    isp1 = IndexedStickyNotePad("ISP-1", "green", 6, 76, 76, 0.85)
    isp2 = IndexedStickyNotePad("ISP-2", "orange", 4, 50, 50, 0.7)
    isp3 = IndexedStickyNotePad("ISP-3", "white", 8, 80, 80, 0.9)
    for isp in (isp1, isp2, isp3):
        print(isp.add_note("Meeting at 10", tags=["work","meeting"]))
        print(isp.add_note("Grocery list: eggs", tags=["personal","shopping"]))
        print(" find_notes 'work' ->", isp.find_notes("work"))
        print(" summary ->", isp.summary())

    print("\n--- Done: simpler unique classes demo complete ---")
