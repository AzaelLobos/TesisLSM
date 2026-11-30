
import { useState } from "react";

// --------------------------------------------------
// Interfaces
// --------------------------------------------------

interface Frase {
  id: number;
  frase: string;
  fecha: string;
}

interface Movimiento {
  mensaje: string;
  movimiento: string;
  frames: number;
  puntos_por_frame: number;
  coordenadas_por_punto: number;
  forma: number[];
  datos: number[][][];
}

// --------------------------------------------------
// Componente principal
// --------------------------------------------------

function App() {

  // Estados para las frases
  const [frase, setFrase] = useState("");
  const [mensaje, setMensaje] = useState("");
  const [frases, setFrases] = useState<Frase[]>([]);

  // Estados para los movimientos
  const [nombreMovimiento, setNombreMovimiento] = useState("ew");
  const [movimiento, setMovimiento] = useState<Movimiento | null>(null);
  const [mensajeMovimiento, setMensajeMovimiento] = useState("");


  // --------------------------------------------------
  // Guardar frase
  // --------------------------------------------------

  const guardarFrase = async () => {

    if (!frase.trim()) {
      setMensaje("Escribe una frase");
      return;
    }

    try {

      const respuesta = await fetch(
        "http://127.0.0.1:8000/api/frases",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            frase: frase,
          }),
        }
      );

      const datos = await respuesta.json();

      if (!respuesta.ok) {
        setMensaje(datos.detail || "Ocurrió un error");
        return;
      }

      setMensaje(
        `Frase guardada correctamente. ID: ${datos.id}`
      );

      setFrase("");

    } catch {

      setMensaje("No se pudo conectar con el backend");

    }
  };


  // --------------------------------------------------
  // Consultar frases
  // --------------------------------------------------

  const obtenerFrases = async () => {

    try {

      const respuesta = await fetch(
        "http://127.0.0.1:8000/api/frases"
      );

      const datos = await respuesta.json();

      if (!respuesta.ok) {
        setMensaje("No se pudieron obtener las frases");
        return;
      }

      setFrases(datos);
      setMensaje("Frases obtenidas correctamente");

    } catch {

      setMensaje("No se pudo conectar con el backend");

    }
  };


  // --------------------------------------------------
  // Consultar movimiento
  // --------------------------------------------------

  const consultarMovimiento = async () => {

    if (!nombreMovimiento.trim()) {
      setMensajeMovimiento("Escribe el nombre de un movimiento");
      return;
    }

    try {

      setMovimiento(null);
      setMensajeMovimiento("Consultando movimiento...");

      const respuesta = await fetch(
        `http://127.0.0.1:8000/api/movimientos/${encodeURIComponent(nombreMovimiento.trim())}`
      );

      const datos = await respuesta.json();

      if (!respuesta.ok) {
        setMensajeMovimiento(
          datos.detail || "No se pudo consultar el movimiento"
        );
        return;
      }

      setMovimiento(datos);

      setMensajeMovimiento(
        "Movimiento consultado correctamente"
      );

    } catch {

      setMensajeMovimiento(
        "No se pudo conectar con el backend"
      );

    }
  };


  // --------------------------------------------------
  // Interfaz
  // --------------------------------------------------

  return (

    <div>

      <h1>Sistema de generación de señas LSM</h1>


      {/* ------------------------------------------ */}
      {/* Guardar frases */}
      {/* ------------------------------------------ */}

      <h2>Guardar frase</h2>

      <input
        type="text"
        value={frase}
        onChange={(e) => setFrase(e.target.value)}
        placeholder="Escribe una frase"
      />

      <button onClick={guardarFrase}>
        Guardar frase
      </button>


      {/* ------------------------------------------ */}
      {/* Consultar frases */}
      {/* ------------------------------------------ */}

      <h2>Frases almacenadas</h2>

      <button onClick={obtenerFrases}>
        Consultar frases
      </button>

      <p>{mensaje}</p>

      <ul>

        {frases.map((item) => (

          <li key={item.id}>
            <strong>{item.id}</strong> - {item.frase}
          </li>

        ))}

      </ul>


      <hr />


      {/* ------------------------------------------ */}
      {/* Consultar movimientos */}
      {/* ------------------------------------------ */}

      <h2>Consultar movimiento de LSM</h2>

      <input
        type="text"
        value={nombreMovimiento}
        onChange={(e) => setNombreMovimiento(e.target.value)}
        placeholder="Nombre del movimiento"
      />

      <button onClick={consultarMovimiento}>
        Consultar movimiento
      </button>

      <p>{mensajeMovimiento}</p>


      {/* ------------------------------------------ */}
      {/* Mostrar información del movimiento */}
      {/* ------------------------------------------ */}

      {movimiento && (

        <div>

          <h3>Información del movimiento</h3>

          <p>
            <strong>Nombre:</strong>{" "}
            {movimiento.movimiento}
          </p>

          <p>
            <strong>Frames:</strong>{" "}
            {movimiento.frames}
          </p>

          <p>
            <strong>Puntos por frame:</strong>{" "}
            {movimiento.puntos_por_frame}
          </p>

          <p>
            <strong>Coordenadas por punto:</strong>{" "}
            {movimiento.coordenadas_por_punto}
          </p>

          <p>
            <strong>Dimensiones:</strong>{" "}
            {movimiento.forma.join(" × ")}
          </p>


          <hr />


          {/* -------------------------------------- */}
          {/* Mostrar coordenadas recibidas */}
          {/* -------------------------------------- */}

          <h3>Datos de las coordenadas</h3>

          <p>
            <strong>Primer frame:</strong>
          </p>

          <pre>
            {JSON.stringify(movimiento.datos[0], null, 2)}
          </pre>


          <p>
            <strong>Primer punto del primer frame:</strong>
          </p>

          <pre>
            {JSON.stringify(movimiento.datos[0][0], null, 2)}
          </pre>


          <p>
            <strong>Total de frames recibidos:</strong>{" "}
            {movimiento.datos.length}
          </p>

        </div>

      )}

    </div>

  );
}

export default App;
