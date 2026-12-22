function compileShader(gl, type, source) {
  const shader = gl.createShader(type);
  gl.shaderSource(shader, source);
  gl.compileShader(shader);

  return shader;
}

export function compileProgram(gl, vertexSource, fragmentSource) {
  const program = gl.createProgram();
  const shaders = [
    compileShader(gl, gl.VERTEX_SHADER, vertexSource),
    compileShader(gl, gl.FRAGMENT_SHADER, fragmentSource),
  ];

  shaders.forEach((shader) => gl.attachShader(program, shader));
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) {
    const notes = shaders.map((shader) => gl.getShaderInfoLog(shader)).join('\n');
    throw new Error(`A drawing program failed: ${gl.getProgramInfoLog(program)}\n${notes}`);
  }

  shaders.forEach((shader) => gl.deleteShader(shader));

  return { program, places: new Map() };
}

export function createUniforms(gl) {
  const find = (bundle, name) => {
    if (!bundle.places.has(name)) {
      bundle.places.set(name, gl.getUniformLocation(bundle.program, name));
    }

    return bundle.places.get(name);
  };

  return {
    number: (bundle, name, value) => gl.uniform1f(find(bundle, name), value),
    whole: (bundle, name, value) => gl.uniform1i(find(bundle, name), value),
    pair: (bundle, name, value) => gl.uniform2f(find(bundle, name), value[0], value[1]),
    triple: (bundle, name, value) => gl.uniform3f(find(bundle, name), value[0], value[1], value[2]),
    triples: (bundle, name, values) => gl.uniform3fv(find(bundle, name), values),
    quads: (bundle, name, values) => gl.uniform4fv(find(bundle, name), values),
    numbers: (bundle, name, values) => gl.uniform1fv(find(bundle, name), values),
    axes: (bundle, name, axes) => gl.uniformMatrix3fv(find(bundle, name), false, axes.flat()),
  };
}
