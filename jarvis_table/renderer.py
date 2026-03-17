import moderngl
import numpy as np
import glm
from model_loader import ModelLoader

class Renderer:
    """ModernGL-based 3D renderer."""
    def __init__(self, ctx, width, height):
        self.ctx = ctx
        self.width = width
        self.height = height
        
        # Simple Shaders
        self.prog = self.ctx.program(
            vertex_shader='''
                #version 330
                uniform mat4 m_proj;
                uniform mat4 m_model;
                uniform mat4 m_view;
                in vec3 in_position;
                in vec3 in_normal;
                out vec3 v_vert;
                out vec3 v_norm;
                void main() {
                    vec4 pos = m_model * vec4(in_position, 1.0);
                    v_vert = pos.xyz;
                    v_norm = normalize((m_model * vec4(in_normal, 0.0)).xyz);
                    gl_Position = m_proj * m_view * pos;
                }
            ''',
            fragment_shader='''
                #version 330
                in vec3 v_vert;
                in vec3 v_norm;
                out vec4 f_color;
                uniform vec3 light_pos;
                void main() {
                    float lum = clamp(dot(normalize(light_pos - v_vert), normalize(v_norm)), 0.0, 1.0) * 0.8 + 0.2;
                    // Blue-ish hologram look
                    f_color = vec4(0.2, 0.6, 1.0, 1.0) * lum;
                }
            '''
        )
        
        # Projection Matrix
        self.m_proj = glm.perspective(glm.radians(45.0), width / height, 0.1, 100.0)
        self.prog['m_proj'].write(self.m_proj)
        self.prog['light_pos'].value = (10, 10, 10)
        
        self.vbo = None
        self.vao = None

    def load_model(self, model_path):
        """Loads a model and creates its VAO."""
        model_data = ModelLoader.load_obj(model_path)
        if model_data is None:
            # Create a simple cube if no model loaded
            model_data = self._create_cube()
            
        self.vbo = self.ctx.buffer(model_data)
        self.vao = self.ctx.simple_vertex_array(self.prog, self.vbo, 'in_position', 'in_normal')

    def render(self, rotation, zoom, translation):
        """Renders the loaded model with transformations."""
        self.ctx.clear(0.05, 0.05, 0.1)  # Dark background
        self.ctx.enable(moderngl.DEPTH_TEST)

        # View Matrix (Camera)
        m_view = glm.translate(glm.mat4(1.0), glm.vec3(0, 0, zoom))
        self.prog['m_view'].write(m_view)

        # Model Matrix (Rotation & Translation)
        m_model = glm.mat4(1.0)
        m_model = glm.translate(m_model, glm.vec3(*translation))
        m_model = glm.rotate(m_model, glm.radians(rotation[0]), glm.vec3(1, 0, 0)) # pitch
        m_model = glm.rotate(m_model, glm.radians(rotation[1]), glm.vec3(0, 1, 0)) # yaw
        self.prog['m_model'].write(m_model)

        if self.vao:
            self.vao.render()

    def _create_cube(self):
        """Fallback cube data (vertices + normals)."""
        vertices = np.array([
            [-1, -1,  1,  0, 0, 1], [ 1, -1,  1,  0, 0, 1], [ 1,  1,  1,  0, 0, 1],
            [-1, -1,  1,  0, 0, 1], [ 1,  1,  1,  0, 0, 1], [-1,  1,  1,  0, 0, 1],
            [-1, -1, -1,  0, 0, -1], [ 1,  1, -1,  0, 0, -1], [ 1, -1, -1,  0, 0, -1],
            [-1, -1, -1,  0, 0, -1], [-1,  1, -1,  0, 0, -1], [ 1,  1, -1,  0, 0, -1],
        ], dtype='f4')
        return vertices
