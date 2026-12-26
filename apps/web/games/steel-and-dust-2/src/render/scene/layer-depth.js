// a layer may be drawn over the nearer ones it lies on (`order`: a reflection on the water)
const depthOf = ({ layer }) => layer.order ?? layer.parallax;

export const byDepth = (first, second) => depthOf(first) - depthOf(second);

// the layers in turn. Someone may go by among them (`among`), behind the first that lies nearer than
// he does: Balaha, far out on the lake
export function drawInDepth(placed, { among, draw }) {
  const nearer = among ? placed.findIndex((each) => depthOf(each) > among.depth) : -1;
  placed.forEach((each, i) => {
    if (i === nearer) {
      among.draw();
    }

    draw(each);
  });
}
