# Inventory drag flow

Confirmed rules: only allowed destinations accept a drag; invalid destinations and cancellation preserve inventory state. A completed valid move survives closing/reopening the inventory. Dropping several times must not duplicate an item. Shared item definitions are outside this task.

Entry: Player opens InventoryPanel; each slot binds a draggable view. InventoryDragController sends a move request to InventoryStore and refreshes the visible slots.

    async void OnDrop(Slot target) {
        view.PlaceItem(target);
        var result = await store.MoveAsync(item.id, target.id);
        if (result.ok) RefreshSlots();
    }

Known observations: move-service unit tests green; startup screen contains the inventory button; Console had no error. There is no drag, cancellation, invalid-target, reopen or persistent-state evidence. This controlled case has read-only source and supplied records, no live pointer or UI-event capability.
