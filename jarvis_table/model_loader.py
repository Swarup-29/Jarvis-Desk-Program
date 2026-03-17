import numpy as np

class ModelLoader:
    """Simple Wavefront .obj file loader."""
    @staticmethod
    def load_obj(file_path):
        """Loads vertices and normals from an OBJ file."""
        vertices = []
        normals = []
        faces = []
        
        try:
            with open(file_path, 'r') as f:
                for line in f:
                    if line.startswith('v '):
                        vertices.append([float(x) for x in line.split()[1:4]])
                    elif line.startswith('vn '):
                        normals.append([float(x) for x in line.split()[1:4]])
                    elif line.startswith('f '):
                        # Simple OBJ face format: f v1/vt1/vn1 v2/vt2/vn2 v3/vt3/vn3
                        parts = line.split()[1:]
                        face = []
                        for part in parts:
                            indices = part.split('/')
                            # Vertex index, texture index (optional), normal index (optional)
                            # OBJ indices are 1-based
                            v_idx = int(indices[0]) - 1
                            vn_idx = int(indices[2]) - 1 if len(indices) > 2 and indices[2] else None
                            face.append((v_idx, vn_idx))
                        faces.append(face)
        except FileNotFoundError:
            print(f"Warning: Model file {file_path} not found.")
            return None

        # Build combined buffer (interleaved V3 N3)
        # For simplicity, we assume one normal per vertex or recalculate if missing.
        data = []
        for face in faces:
            # OBJ faces can be polygons; we triangulate roughly (assuming convex)
            for i in range(1, len(face) - 1):
                # Triangle: [0, i, i+1]
                for idx in [0, i, i+1]:
                    v_idx, vn_idx = face[idx]
                    # Vertex
                    data.extend(vertices[v_idx])
                    # Normal
                    if vn_idx is not None and vn_idx < len(normals):
                        data.extend(normals[vn_idx])
                    else:
                        data.extend([0, 0, 1])  # Default normal
                        
        return np.array(data, dtype='f4')
