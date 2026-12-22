const BYTES = 4;

function describe(gl, { sizes, first = 0, perInstance = false }) {
  const stride = sizes.reduce((sum, size) => sum + size, 0) * BYTES;
  let start = 0;

  sizes.forEach((size, i) => {
    gl.enableVertexAttribArray(first + i);
    gl.vertexAttribPointer(first + i, size, gl.FLOAT, false, stride, start);
    gl.vertexAttribDivisor(first + i, perInstance ? 1 : 0);
    start += size * BYTES;
  });

  return stride;
}

export function createMesh(gl, numbers, { sizes, dynamic = false, perInstance = false }) {
  const vertices = gl.createVertexArray();
  const buffer = gl.createBuffer();
  gl.bindVertexArray(vertices);
  gl.bindBuffer(gl.ARRAY_BUFFER, buffer);
  gl.bufferData(gl.ARRAY_BUFFER, numbers, dynamic ? gl.DYNAMIC_DRAW : gl.STATIC_DRAW);

  const stride = describe(gl, { sizes, perInstance });
  gl.bindVertexArray(null);

  return { vertices, buffer, count: numbers.byteLength / stride };
}

export function createCrowd(gl, numbers, limit) {
  const mesh = createMesh(gl, numbers, { sizes: [3, 3, 2] });
  const places = gl.createBuffer();
  gl.bindVertexArray(mesh.vertices);
  gl.bindBuffer(gl.ARRAY_BUFFER, places);
  gl.bufferData(gl.ARRAY_BUFFER, limit * 5 * BYTES, gl.DYNAMIC_DRAW);
  describe(gl, { sizes: [3, 2], first: 3, perInstance: true });
  gl.bindVertexArray(null);

  return { ...mesh, places, limit };
}

export function refill(gl, mesh, { buffer, numbers, length }) {
  gl.bindVertexArray(mesh.vertices);
  gl.bindBuffer(gl.ARRAY_BUFFER, buffer ?? mesh.buffer);
  gl.bufferSubData(gl.ARRAY_BUFFER, 0, numbers, 0, length);
}
