using UnityEngine;
using UnityEngine.EventSystems;

public sealed class ButtonMotion : MonoBehaviour, IPointerEnterHandler, IPointerExitHandler
{
    public RectTransform Target;
    public void OnPointerEnter(PointerEventData eventData) => Target.localScale = Vector3.one * 1.08f;
    public void OnPointerExit(PointerEventData eventData) => Target.localScale = Vector3.one;
}
